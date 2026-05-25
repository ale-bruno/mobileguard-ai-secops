import os
import sys
import json
from google import genai
from google.genai import types

def run_ai_audit(file_path):
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        sys.exit(1)

    # 1. Lê o código-fonte Android que foi alterado
    with open(file_path, "r", encoding="utf-8") as f:
        source_code = f.read()

    # 2. Lê o prompt base de segurança
    rules_path = os.path.join(os.path.dirname(__file__), "security-rules.txt")
    with open(rules_path, "r", encoding="utf-8") as f:
        prompt_base = f.read()

    # 3. Injeta o código do app dentro do prompt (RAG / Context Injection)
    final_prompt = prompt_base.replace("{SOURCE_CODE}", source_code)

    # 4. Inicializa o cliente oficial da API do Gemini utilizando a chave do pipeline
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("🚨 [DevSecOps Error] GEMINI_API_KEY secret is missing in GitHub.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    try:
        # 5. Faz a chamada forçando estruturação limpa
        response = client.models.generate_content(
            model='gemini-2.5-flash', # Modelo rápido, moderno e ideal para automações de texto
            contents=final_prompt,
        )

        clean_json = response.text.strip()
        vulnerabilities = json.loads(clean_json)

        # 6. Tomada de decisão do Pipeline DevSecOps
        if len(vulnerabilities) > 0:
            print(f"\n❌ [AppSec Alert] AI found {len(vulnerabilities)} vulnerabilities:")
            for issue in vulnerabilities:
                print(f"- [{issue['severity']}] Line {issue['line']}: {issue['vulnerability']}. Fix: {issue['fix']}")
            # Força o GitHub Actions a ficar "Vermelho" (Falhar o Build)
            sys.exit(1)
        else:
            print("✅ [AppSec Pass] AI analysis cleared. No vulnerabilities found.")
            sys.exit(0)

    except json.JSONDecodeError:
        print("🚨 [Prompt Error] AI failed to deliver clean JSON. Output was:")
        print(response.text)
        sys.exit(1)
    except Exception as e:
        print(f"🚨 Connection/API Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scanner.py <path_to_kotlin_file>")
        sys.exit(1)
    run_ai_audit(sys.argv[1])
