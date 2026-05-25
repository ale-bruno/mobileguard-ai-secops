package com.exemplo.mobileguard

import android.content.Context
import android.os.Bundle
import android.util.Log
import android.webkit.WebView
import androidx.appcompat.app.AppCompatActivity

class VulnerableActivity : AppCompatActivity() {

    // FALHA 1 (OWASP M1): Chave de API exposta diretamente no código (Hardcoded)
    private val PAYMENT_GATEWAY_KEY = "sk_live_51Nx...TEST_SECRET_KEY_9921"

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_vulnerable)

        // FALHA 2 (OWASP M1): Uso de SharedPreferences simples sem criptografia
        val preferences = getSharedPreferences("user_session", Context.MODE_PRIVATE)
        val userToken = preferences.getString("auth_token", "")

        // FALHA 3 (OWASP M2): Vazamento de dados confidenciais nos logs de produção
        Log.d("DEBUG_TAG", "Sessão do utilizador recuperada. Token: $userToken")

        // FALHA 4 (OWASP M7): Entrada de Deep Link injetada diretamente numa WebView sem validação
        val webView = findViewById<WebView>(R.id.main_webview)
        val dataFromIntent = intent.data?.getQueryParameter("target_url")
        
        if (dataFromIntent != null) {
            // Se um atacante enviar um link malicioso via Intent, a WebView vai executá-lo
            webView.loadUrl(dataFromIntent) 
        }
    }
}
