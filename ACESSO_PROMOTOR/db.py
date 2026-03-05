from supabase import create_client

class SupabaseDB:
    def __init__(self):
        self._client = None

    def conectar(self):
        """Estabelece a conexão com o Supabase, se ainda não estiver conectado."""
        if self._client is None:
            try:
                SUPABASE_URL = "https://yhymtjlprloswmbvkpyr.supabase.com"  # Substitua pelo URL do seu projeto
                SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InloeW10amxwcmxvc3dtYnZrcHlyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NDE3ODAxMDAsImV4cCI6MjA1NzM1NjEwMH0.C02dPL5Tut26kAi9ZsZGwhuzVy5nJUPEimknJpfz060"  # Substitua pela chave de API do seu projeto

                # Criar cliente Supabase sem HTTP/2
                self._client = create_client(SUPABASE_URL, SUPABASE_KEY, {
                    "http_client": {"http2": False}
                })
                print("Conectado ao Supabase com sucesso!")
            except Exception as e:
                print(f"Erro ao conectar ao Supabase: {e}")
                self._client = None
        return self._client
