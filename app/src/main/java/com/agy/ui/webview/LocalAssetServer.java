package com.agy.ui.webview;

import android.content.Context;
import android.net.Uri;
import android.webkit.WebResourceResponse;

/**
 * Kept as a WebView interception seam. The current language server owns and
 * serves its UI bundle, so Android must let every loopback request reach it.
 */
public final class LocalAssetServer {

    private static final String TAG = "WebViewHost";

    public WebResourceResponse intercept(Context context, Uri uri, String method, int enginePort) {
        // Since core 2.41 the language server owns the UI bundle and serves it
        // together with the matching RPC schema. Never shadow it with the
        // legacy APK web bundle.
        return null;
    }
}
