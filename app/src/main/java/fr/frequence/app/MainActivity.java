package fr.frequence.app;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.os.Message;
import android.webkit.CookieManager;
import android.webkit.MimeTypeMap;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.util.LinkedHashSet;
import java.util.Locale;
import java.util.Set;

/** Ouvre une app Fréquence (artifact claude.ai) en plein écran, sans l'interface de Chrome. */
public class MainActivity extends Activity {

    // Domaines qui restent dans l'app (connexion, page de l'app). Le reste s'ouvre dans le navigateur.
    private static final String[] INTERNAL = {
        "claude.ai", "anthropic.com", "claudeusercontent.com",
        "accounts.google.com", "appleid.apple.com"
    };

    private static final int CHOIX_FICHIER = 1;

    private WebView web;
    private ValueCallback<Uri[]> attenteFichier;

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        web = new WebView(this);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setJavaScriptCanOpenWindowsAutomatically(true);
        s.setSupportMultipleWindows(true);
        // Retire la marque « WebView » de l'identifiant du navigateur, que certains écrans de connexion refusent.
        s.setUserAgentString(s.getUserAgentString().replace("; wv", ""));

        CookieManager cookies = CookieManager.getInstance();
        cookies.setAcceptCookie(true);
        cookies.setAcceptThirdPartyCookies(web, true);

        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                if (!req.isForMainFrame()) return false;
                Uri u = req.getUrl();
                if (isInternal(u)) return false;
                openOutside(u);
                return true;
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                CookieManager.getInstance().flush();
            }
        });

        // Liens ouverts « dans un nouvel onglet » (sources d'un article, etc.).
        web.setWebChromeClient(new WebChromeClient() {
            // Champ « joindre un fichier » d'une page : sans ceci, la WebView l'ignore.
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> retour, FileChooserParams params) {
                if (attenteFichier != null) attenteFichier.onReceiveValue(null);
                attenteFichier = retour;
                Intent choix = params.createIntent();
                // createIntent() ne garde que le premier type accepté : on les remet tous.
                String[] types = typesMime(String.join(",", params.getAcceptTypes()).split(","));
                if (types.length > 1) {
                    choix.setType("*/*");
                    choix.putExtra(Intent.EXTRA_MIME_TYPES, types);
                }
                try {
                    startActivityForResult(choix, CHOIX_FICHIER);
                } catch (Exception e) {
                    attenteFichier = null;
                    return false;
                }
                return true;
            }

            @Override
            public boolean onCreateWindow(WebView view, boolean isDialog, boolean isUserGesture, Message resultMsg) {
                WebView popup = new WebView(MainActivity.this);
                popup.setWebViewClient(new WebViewClient() {
                    @Override
                    public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {
                        Uri u = req.getUrl();
                        if (isInternal(u)) web.loadUrl(u.toString());
                        else openOutside(u);
                        v.destroy();
                        return true;
                    }
                });
                WebView.WebViewTransport transport = (WebView.WebViewTransport) resultMsg.obj;
                transport.setWebView(popup);
                resultMsg.sendToTarget();
                return true;
            }
        });

        if (saved != null) web.restoreState(saved);
        else web.loadUrl(BuildConfig.START_URL);
    }

    private static boolean isInternal(Uri u) {
        String scheme = u.getScheme();
        String host = u.getHost();
        if (host == null || !("https".equals(scheme) || "http".equals(scheme))) return false;
        for (String d : INTERNAL) {
            if (host.equals(d) || host.endsWith("." + d)) return true;
        }
        return false;
    }

    /** Une page peut demander « .csv » ; Android ne filtre que par type MIME. */
    private static String[] typesMime(String[] demandes) {
        Set<String> types = new LinkedHashSet<>();
        for (String d : demandes) {
            String t = d.trim().toLowerCase(Locale.ROOT);
            if (t.startsWith(".")) {
                t = MimeTypeMap.getSingleton().getMimeTypeFromExtension(t.substring(1));
                if (t == null) continue;
            }
            if (!t.isEmpty()) types.add(t);
            // Selon les téléphones, un relevé bancaire porte l'un ou l'autre de ces types.
            if (t.contains("csv") || t.contains("comma-separated")) {
                types.add("text/csv");
                types.add("text/comma-separated-values");
                types.add("application/vnd.ms-excel");
                types.add("text/plain");
            }
        }
        return types.toArray(new String[0]);
    }

    private void openOutside(Uri u) {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, u));
        } catch (Exception ignored) {
        }
    }

    @Override
    protected void onActivityResult(int demande, int resultat, Intent donnees) {
        super.onActivityResult(demande, resultat, donnees);
        if (demande != CHOIX_FICHIER || attenteFichier == null) return;
        attenteFichier.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultat, donnees));
        attenteFichier = null;
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onPause() {
        super.onPause();
        CookieManager.getInstance().flush();
    }
}
