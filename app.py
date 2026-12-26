import os, json, time, threading, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"
BASE = "https://raw.githubusercontent.com/edgarbettencourt007/pesadelo-bot/main/"
avisos = {}

FOTOS = {
    "inicio": "início.jpg",
    "menu": "menu.jpg",
    "ajuda": "ajuda.jpg",
    "regras": "regras2.jpg",
    "pagamento": "pagamento.jpg",
    "contacto": "contactos.jpg",
    "canal": "canal.jpg",
    "banir": "banir.jpg",
    "fechar": "fechar.jpg",
}

def api(metodo, dados=None):
    try:
        corpo = json.dumps(dados or {}).encode()
        req = urllib.request.Request(
            API + metodo,
            data=corpo,
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=35) as r:
            return json.loads(r.read())
    except Exception as e:
        print("Erro:", e)
        return {}

def enviar(chat_id, texto):
    api("sendMessage", {
        "chat_id": chat_id,
        "text": texto,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    })

def enviar_foto(chat_id, foto, legenda):
    url = BASE + urllib.parse.quote(FOTOS[foto])
    r = api("sendPhoto", {
        "chat_id": chat_id,
        "photo": url,
        "caption": legenda,
        "parse_mode": "HTML"
    })
    if not r.get("ok"):
        enviar(chat_id, legenda)

def eh_admin(chat_id, user_id):
    if chat_id > 0:
        return True
    r = api("getChatMember", {"chat_id": chat_id, "user_id": user_id})
    return r.get("result", {}).get("status") in ("creator", "administrator")

def tratar(msg):
    chat_id = msg["chat"]["id"]
    user = msg.get("from", {})
    texto = (msg.get("text") or "").strip()
    comando = texto.split()[0].lower().split("@")[0] if texto else ""

    if "new_chat_members" in msg:
        for membro in msg["new_chat_members"]:
            if not membro.get("is_bot"):
                enviar_foto(chat_id, "inicio",
                    f"👋 <b>Seja bem-vindo(a), {membro.get('first_name','Membro')}!</b>\n\n"
                    "🌐 <b>Tuto Moz Way CHAT</b>\n"
                    "Tecnologia • Tutoriais • Moçambique 🇲🇿\n\n"
                    "Escreve <b>.menu</b> para ver os comandos.\n"
                    "Escreve <b>.regras</b> para ler as regras.\n\n"
                    "✍️ Edgar Patrick Devlop")
        return

    if not comando.startswith((".", "/")):
        return
    comando = "." + comando[1:]

    if comando in (".inicio", ".start"):
        enviar_foto(chat_id, "inicio",
            "🌐 <b>TUTO MOZ WAY</b>\n\n"
            "Eu sou o <b>PESADELO</b>, bot oficial do grupo.\n\n"
            "Escreve <b>.menu</b> para ver tudo que sei fazer.\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando == ".menu":
        enviar_foto(chat_id, "menu",
            "☠️ <b>MENU DO PESADELO</b>\n\n"
            "<b>Para todos:</b>\n"
            ".menu - ver este menu\n"
            ".ajuda - ajuda e tutoriais\n"
            ".regras - regras do grupo\n"
            ".pagamento - formas de pagamento\n"
            ".contacto - falar com o admin\n"
            ".canal - canal e grupo\n"
            ".inicio - mensagem inicial\n\n"
            "<b>Só admins:</b>\n"
            ".banir - responde à mensagem do membro\n"
            ".expulsar - responde à mensagem do membro\n"
            ".advertir - responde à mensagem do membro\n"
            ".silenciar - silenciar 1 hora\n"
            ".fechar - fechar o grupo\n"
            ".abrir - abrir o grupo\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando in (".ajuda", ".tutoriais"):
        enviar_foto(chat_id, "ajuda",
            "🆘 <b>AJUDA - TUTO MOZ WAY</b>\n\n"
            "Faz a tua pergunta aqui no grupo, com calma e respeito.\n\n"
            "Não vás ao privado do admin com perguntas que podem ser resolvidas aqui.\n\n"
            "Escreve <b>.menu</b> para ver os comandos.\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando == ".regras":
        enviar_foto(chat_id, "regras",
            "📜 <b>REGRAS DO GRUPO</b>\n\n"
            "1. Respeita todos os membros.\n"
            "2. Nada de insultos, spam ou links sem permissão.\n"
            "3. Nada de conteúdo impróprio.\n"
            "4. Não precisas te apresentar ao entrar.\n"
            "5. Não chames o admin no privado sem assunto.\n"
            "6. Perguntas que podem ser resolvidas no grupo, faz aqui.\n"
            "7. Privado só para pagamento, comprovativo ou assunto pessoal.\n\n"
            "Quem não cumprir pode ser advertido, silenciado, expulso ou banido.\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando == ".pagamento":
        enviar_foto(chat_id, "pagamento",
            "💳 <b>FORMAS DE PAGAMENTO</b>\n\n"
            "🟡 <b>e-Mola - Movitel</b>\n"
            "<code>868164094</code>\n"
            "Nome: Edgar Patrick\n\n"
            "🔴 <b>M-Pesa - Vodacom</b>\n"
            "<code>856894094</code>\n"
            "⚠️ Antes de transferir para este 85, pergunta primeiro no privado.\n\n"
            "Depois envia o print/comprovativo no privado.\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando in (".contacto", ".contactos"):
        enviar_foto(chat_id, "contacto",
            "📞 <b>CONTACTO DO ADMIN</b>\n\n"
            "WhatsApp: <code>868164094</code>\n\n"
            "⚠️ Privado só para pagamento, comprovativo ou assunto pessoal.\n"
            "Perguntas de tutoriais faz aqui no grupo.\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando in (".canal", ".grupo"):
        enviar_foto(chat_id, "canal",
            "🌐 <b>TUTO MOZ WAY</b>\n\n"
            "Tecnologia • Tutoriais • Moçambique 🇲🇿\n\n"
            "👥 Grupo: https://t.me/tutomozwaychat\n\n"
            "✍️ Edgar Patrick Devlop")

    elif comando in (".banir", ".expulsar", ".advertir", ".silenciar", ".fechar", ".abrir"):
        if not eh_admin(chat_id, user.get("id")):
            enviar(chat_id, "⛔ Esse comando é só para admins.")
            return

        if comando == ".fechar":
            api("setChatPermissions", {
                "chat_id": chat_id,
                "permissions": {"can_send_messages": False}
            })
            enviar_foto(chat_id, "fechar",
                "🔒 <b>GRUPO FECHADO</b>\n\nSó admins podem enviar mensagens agora.\n\n✍️ Edgar Patrick Devlop")
            return

        if comando == ".abrir":
            api("setChatPermissions", {
                "chat_id": chat_id,
                "permissions": {
                    "can_send_messages": True,
                    "can_send_polls": True,
                    "can_send_other_messages": True,
                    "can_add_web_page_previews": True
                }
            })
            enviar_foto(chat_id, "fechar",
                "🔓 <b>GRUPO ABERTO</b>\n\nJá podem enviar mensagens.\n\n✍️ Edgar Patrick Devlop")
            return

        resposta = msg.get("reply_to_message")
        if not resposta:
            enviar(chat_id, "⚠️ Responde à mensagem do membro e escreve o comando outra vez.")
            return

        alvo = resposta["from"]
        alvo_id = alvo["id"]
        nome = alvo.get("first_name", "Membro")

        if comando == ".advertir":
            chave = f"{chat_id}:{alvo_id}"
            avisos[chave] = avisos.get(chave, 0) + 1
            enviar_foto(chat_id, "banir",
                f"⚠️ <b>ADVERTÊNCIA {avisos[chave]}/3</b>\n\n"
                f"{nome}, respeita as regras do grupo.\n"
                "Escreve <b>.regras</b> para reler.\n\n"
                "✍️ Edgar Patrick Devlop")

        elif comando == ".silenciar":
            api("restrictChatMember", {
                "chat_id": chat_id,
                "user_id": alvo_id,
                "permissions": {"can_send_messages": False},
                "until_date": int(time.time()) + 3600
            })
            enviar_foto(chat_id, "banir",
                f"🔇 <b>{nome} foi silenciado por 1 hora.</b>\n\n✍️ Edgar Patrick Devlop")

        elif comando == ".expulsar":
            api("banChatMember", {"chat_id": chat_id, "user_id": alvo_id})
            api("unbanChatMember", {
                "chat_id": chat_id,
                "user_id": alvo_id,
                "only_if_banned": True
            })
            enviar_foto(chat_id, "banir",
                f"👢 <b>{nome} foi expulso do grupo.</b>\n\n✍️ Edgar Patrick Devlop")

        elif comando == ".banir":
            api("banChatMember", {"chat_id": chat_id, "user_id": alvo_id})
            enviar_foto(chat_id, "banir",
                f"☠️ <b>{nome} foi BANIDO.</b>\n\nO PESADELO não perdoa.\n\n✍️ Edgar Patrick Devlop")

def correr_bot():
    offset = None
    while True:
        dados = {"timeout": 30}
        if offset:
            dados["offset"] = offset
        r = api("getUpdates", dados)
        for update in r.get("result", []):
            offset = update["update_id"] + 1
            if "message" in update:
                tratar(update["message"])
        if not r.get("ok"):
            time.sleep(5)

class Servidor(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"PESADELO online - Tuto Moz Way")
    def log_message(self, *args):
        pass

threading.Thread(target=correr_bot, daemon=True).start()

if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", porta), Servidor).serve_forever()
