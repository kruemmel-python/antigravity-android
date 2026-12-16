package com.agy.ui.webview;

import android.content.Context;
import android.util.Log;
import android.webkit.WebView;

import com.agy.bridge.AndroidBridge;
import com.agy.theme.ThemeManager;
import com.agy.util.CoreUrl;

import org.json.JSONObject;

import java.io.OutputStream;
import java.net.URL;

import javax.net.ssl.HttpsURLConnection;

/**
 * Loads the UI bundled by the active language server.  Current Antigravity
 * releases ship their UI with the core; keeping a second, static web bundle in
 * the APK would leave Android on an older UI and protocol revision.
 */
public final class AppLoader {

    private static final String TAG = "WebViewHost";
    private AppLoader() {
    }

    public static void load(Context context, WebView webView, ThemeManager theme,
                            AndroidBridge bridge) {
        int port = bridge.getEnginePort();
        // Paint the WebView in the persisted theme BEFORE loading so any frame
        // shown under the fading splash matches the in-app background (no
        // white/dark mismatch flash).
        if (theme != null) {
            theme.applyToWebView(webView);
        }
        new Thread(new Runnable() {
            @Override
            public void run() {
                String origin = CoreUrl.startUrl(port);
                String bootstrap = mintBootstrapToken(origin, bridge.getCsrfToken());
                final String target = bootstrap == null ? origin : origin + "#t=" + bootstrap;
                webView.post(new Runnable() {
                    @Override
                    public void run() {
                        webView.loadUrl(target);
                    }
                });
            }
        }, "CoreUiBootstrap").start();
    }

    /** Mints the short-lived UI token required by current language servers. */
    private static String mintBootstrapToken(String origin, String csrfToken) {
        HttpsURLConnection connection = null;
        try {
            connection = (HttpsURLConnection) new URL(origin + "auth/mint").openConnection();
            connection.setConnectTimeout(5000);
            connection.setReadTimeout(5000);
            connection.setRequestMethod("POST");
            connection.setDoOutput(true);
            connection.setRequestProperty("Content-Type", "application/json");
            connection.setRequestProperty("x-codeium-csrf-token", csrfToken);
            try (OutputStream output = connection.getOutputStream()) {
                output.write("{}".getBytes("UTF-8"));
            }
            if (connection.getResponseCode() != 200) {
                Log.w(TAG, "UI bootstrap endpoint returned " + connection.getResponseCode());
                return null;
            }
            java.io.InputStream input = connection.getInputStream();
            java.io.ByteArrayOutputStream bytes = new java.io.ByteArrayOutputStream();
            byte[] buffer = new byte[1024];
            int read;
            while ((read = input.read(buffer)) != -1 && bytes.size() < 16 * 1024) {
                bytes.write(buffer, 0, read);
            }
            input.close();
            String token = new JSONObject(bytes.toString("UTF-8")).optString("bootstrapToken", "");
            return token.isEmpty() ? null : android.net.Uri.encode(token);
        } catch (Exception e) {
            Log.w(TAG, "cannot mint UI bootstrap token", e);
            return null;
        } finally {
            if (connection != null) {
                connection.disconnect();
            }
        }
    }
}
