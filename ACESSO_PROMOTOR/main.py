import flet as ft
import os
import httpx
from supabase import create_client, Client
from supabase.lib.client_options import ClientOptions

# --- CONFIGURAÇÃO DEFINITIVA ---
url = "https://zhybocigekttsqjukndj.supabase.co"
key = "sb_publishable_eyVPvZkjrcwugDNhe6DgiA_vchnlmiE"

# Criamos o cliente HTTP ignorando o SSL
custom_http_client = httpx.Client(verify=False)

# Inicializamos o ClientOptions garantindo que ele tenha os atributos básicos
# Se o erro de 'storage' persistir, vamos instanciar sem argumentos e injetar
opts = ClientOptions()
opts.http_client = custom_http_client

# Caso a sua versão peça especificamente o storage, adicionamos uma proteção:
if not hasattr(opts, 'storage'):
    opts.storage = None 

# Inicializa o cliente
try:
    supabase: Client = create_client(url, key, options=opts)
except Exception as e:
    # Backup: Se o ClientOptions falhar de qualquer jeito, tentamos a forma bruta
    print(f"Erro ao usar ClientOptions: {e}. Tentando inicialização simplificada...")
    supabase: Client = create_client(url, key)
# ----------------------------------

def main(page: ft.Page):
    page.title = "Registro de Presenças"
    page.scroll = "auto"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Campos
    Loja = ft.TextField(label="Loja", border_color="blue")
    Nome_Promotor = ft.TextField(label="Nome do Promotor")
    Dta_Hra_Ent = ft.TextField(label="Entrada (YYYY-MM-DD HH:MM:SS)")
    Dta_Hra_Sai = ft.TextField(label="Saída (YYYY-MM-DD HH:MM:SS)")
    Empresa = ft.TextField(label="Empresa")

    status = ft.Text()

    def salvar(e):
        try:
            data = {
                "loja": Loja.value,
                "Nome_Promotor": Nome_Promotor.value,
                "data_presencao": Dta_Hra_Ent.value,
                "hora_entrada": Dta_Hra_Sai.value,
                "empresa_do_promotor": Empresa.value,
            }
            
            # Nota: se o erro for apenas de SSL no salvamento, o httpx.Client(verify=False) 
            # lá em cima deve resolver agora.
            supabase.table("promotor_acesso").insert(data).execute()
            
            status.value = "✅ Registro salvo com sucesso!"
            status.color = "green"
        except Exception as err:
            status.value = f"❌ Erro ao salvar: {err}"
            status.color = "red"
        
        page.update()

    page.add(
        ft.Column([
            ft.Text("Controle de Acesso", size=30, weight="bold"),
            Loja, Nome_Promotor, Dta_Hra_Ent, Dta_Hra_Sai, Empresa,
            ft.ElevatedButton("Salvar", on_click=salvar, width=200),
            status
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

if __name__ == "__main__":
    ft.app(target=main, view=ft.WEB_BROWSER, port=int(os.environ.get("PORT", 10000)))
    
# import flet as ft
# import os
# from supabase import create_client


# # Configuração Supabase
# url = "https://zhybocigekttsqjukndj.supabase.co"
# key = "sb_publishable_eyVPvZkjrcwugDNhe6DgiA_vchnlmiE"
# supabase = create_client(url, key)

# # # Exemplo de requisição com verificação explícita
# # import httpx
# # r = httpx.get(url, verify=certifi.where())
# # print(r.status_code)


# def main(page: ft.Page):
#     page.title = "Registro de Presenças"
#     page.scroll = "auto"

#     # Campos
#     Loja = ft.TextField(label="Loja")
#     Nome_Promotor = ft.TextField(label="Nome")
#     Dta_Hra_Ent = ft.TextField(label="Data da Presença (YYYY-MM-DD HH:MM:SS)")
#     Dta_Hra_Sai = ft.TextField(label="Data da Saída (YYYY-MM-DD HH:MM:SS)")
#     Empresa = ft.TextField(label="Empresa do Promotor")

#     status = ft.Text()

#     def salvar(e):
#         data = {
#             "loja": Loja.value,
#             "Nome_Promotor": Nome_Promotor.value,
#             "data_presencao": Dta_Hra_Ent.value,
#             "hora_entrada": Dta_Hra_Sai.value,
#             "empresa_do_promotor": Empresa.value,
#         }
#         supabase.table("promotor_acesso").insert(data).execute()
#         status.value = "Registro salvo com sucesso!"
#         page.update()

#     # Layout
#     page.add(
#         Loja,
#         Nome_Promotor,
#         Dta_Hra_Ent,
#         Dta_Hra_Sai,
#         Empresa,
#         ft.ElevatedButton("Salvar", on_click=salvar),
#         status
#     )

# # ft.app(target=main, view=ft.WEB_BROWSER)
# ft.app(target=main, view=ft.WEB_BROWSER, port=int(os.environ.get("PORT", 10000)))
