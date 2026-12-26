import os, json, re, time, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"
GRUPO = "https://t.me/tutomozwaychat"
vistos = {}
avisos = {}

def api(metodo, dados=None):
    req = urllib.request.Request(API + metodo, data=json.dumps(dados or {}).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except Exception as e:
        print("Erro:", e)
        return {}

def enviar(chat_id, texto):
    api("sendMessage", {"chat_id": chat_id, "text": texto})

def eh_admin(chat_id, user_id):
    m = api("getChatMember", {"chat_id": chat_id, "user_id": user_id}).get("result", {})
    return m.get("status") in ("creator", "administrator")

MENU = """🌐 Tuto Moz Way — Menu

.inicio - Iniciar
.menu - Ver o menu
.ajuda - Como usar
.canal - Canal oficial
.grupo - Grupo oficial
.tutoriais - Tutoriais
.contacto - Falar com o dono
.pagamento - Formas de pagamento
.regras - Regras do grupo
.meuid - Ver o teu ID

👑 Só admins:
.banir .desbanir .expulsar
.silenciar .liberar .advertir
.fechar .abrir .fixar .aviso

— Edgar Patrick Devlop"""

REGRAS = """📌 Regras do Tuto Moz Way

1. Respeita todos os membros
2. Nada de spam ou links sem permissão
3. Nada de ofensas ou conteúdo impróprio
4. Dúvidas só sobre o tema do grupo

Quem desrespeitar será advertido, silenciado ou banido.

— Edgar Patrick Devlop"""

def alvo(msg, texto):
    if "reply_to_message" in msg:
        u = msg["reply_to_message"]["from"]
        return u["id"], u.get("first_name", "utilizador")
    m = re.search(r"@(\w+)", texto)
    if m and m.group(1).lower() in vistos:
        return vistos[m.group(1).lower()]
    return None, None

def responder(msg):
    chat_id = msg["chat"]["id"]
    texto_original = (msg.get("text") or "").strip()
    texto = texto_original.lower()
    user = msg.get("from", {})
    nome = user.get("first_name", "amigo")
    if user.get("username"):
        vistos[user["username"].lower()] = (user["id"], nome)
    grupo = msg["chat"]["type"] in ("group", "supergroup")

    if "new_chat_members" in msg:
        for m in msg["new_chat_members"]:
            if m.get("is_bot"):
                continue
            if m.get("username"):
                vistos[m["username"].lower()] = (m["id"], m.get("first_name", ""))
            enviar(chat_id, f"""🌐 Bem-vindo ao Tuto Moz Way, {m.get('first_name','')}! ⚡

Aqui partilhamos tutoriais, dicas de tecnologia, truques para telemóvel e internet, tudo explicado de forma simples.

📌 Respeita todos, evita spam e links sem permissão, e tira as tuas dúvidas sem medo.

— Edgar Patrick Devlop""")
        return

    cmd = texto.split()[0].split("@")[0] if texto else ""

    if cmd in ("/start", ".inicio", "/inicio"):
        enviar(chat_id, f"Olá {nome}! Eu sou o Pesadelo 💻⛔, BOT oficial do Tuto Moz Way 🌐\n\n" + MENU)
        return
    if cmd in ("/menu", ".menu"):
        enviar(chat_id, MENU); return
    if cmd in ("/ajuda", ".ajuda"):
        enviar(chat_id, "Usa .menu para ver os comandos. No grupo, tira a tua dúvida e espera resposta de um admin."); return
    if cmd in ("/canal", ".canal"):
        enviar(chat_id, "🌐 Canal oficial Tuto Moz Way em breve aqui. Entra no grupo: " + GRUPO); return
    if cmd in ("/grupo", ".grupo"):
        enviar(chat_id, "👥 Grupo oficial:\n" + GRUPO); return
    if cmd in ("/tutoriais", ".tutoriais"):
        enviar(chat_id, "📱 Tutoriais são postados no canal e discutidos no grupo:\n" + GRUPO); return
    if cmd in ("/contacto", ".contacto"):
        enviar(chat_id, """👑 Contacto oficial

Nome: Edgar Patrick Devlop 🌐
WhatsApp: 868164094
Link direto: https://wa.me/258868164094

Horário de atendimento: responde assim que possível.
Para assuntos do grupo, chama no privado.

— Tuto Moz Way""")
        return
    if cmd in ("/pagamento", ".pagamento"):
        enviar(chat_id, """💳 Formas de pagamento

🟠 e-Mola (Movitel)
Número: 868164094
Nome: Edgar Patrick 🌐♥️

🔴 M-Pesa (【entity-Vodacom¦canonical_name=Vodacom】)
Número: 856894094
⚠️ Antes de transferir para este 85, pergunta primeiro no meu privado.

✅ Após a transação, manda o print do comprovativo no meu privado.
⏳ Aguarda a confirmação antes de receberes o serviço/produto.

⚠️ Nunca mandes o teu PIN a ninguém, nem a mim.

— Edgar Patrick Devlop""")
        return
    if cmd in ("/regras", ".regras"):
        enviar(chat_id, REGRAS); return
    if cmd in ("/meuid", ".meuid"):
        enviar(chat_id, f"🆔 O teu ID: {user.get('id')}\n🆔 ID deste chat: {chat_id}"); return

    comandos_admin = (".banir",".desbanir",".expulsar",".silenciar",".liberar",".advertir",".fechar",".abrir",".fixar",".aviso")
    if grupo and cmd in comandos_admin:
        if not eh_admin(chat_id, user["id"]):
            return
        if cmd == ".fechar":
            api("setChatPermissions", {"chat_id": chat_id, "permissions": {"can_send_messages": False}})
            enviar(chat_id, "🔒 Grupo fechado pelo admin. Só admins podem falar agora.")
            return
        if cmd == ".abrir":
            api("setChatPermissions", {"chat_id": chat_id, "permissions": {"can_send_messages": True, "can_send_audios": True, "can_send_documents": True, "can_send_photos": True, "can_send_videos": True, "can_send_video_notes": True, "can_send_voice_notes": True, "can_send_polls": True, "can_send_other_messages": True, "can_add_web_page_previews": True, "can_invite_users": True}})
            enviar(chat_id, "🔓 Grupo aberto! Já podem falar. 🌐")
            return
        if cmd == ".aviso":
            partes = texto_original.split(None, 1)
            aviso = partes[1] if len(partes) > 1 else ""
            enviar(chat_id, "📢 AVISO\n\n" + aviso + "\n\n— Edgar Patrick Devlop") if aviso else enviar(chat_id, "Escreve assim: .aviso a tua mensagem")
            return
        if cmd == ".fixar":
            if "reply_to_message" in msg:
                api("pinChatMessage", {"chat_id": chat_id, "message_id": msg["reply_to_message"]["message_id"]})
            else:
                enviar(chat_id, "Responde à mensagem que queres fixar e escreve .fixar")
            return

        uid, unome = alvo(msg, texto_original)
        if not uid:
            enviar(chat_id, "Responde à mensagem da pessoa, ou usa @nome de quem já falou no grupo. Exemplo: .banir @nome")
            return
        if cmd == ".banir":
            api("banChatMember", {"chat_id": chat_id, "user_id": uid})
            enviar(chat_id, f"⛔ {unome} foi banido do grupo.")
        elif cmd == ".desbanir":
            api("unbanChatMember", {"chat_id": chat_id, "user_id": uid, "only_if_banned": True})
            enviar(chat_id, f"✅ {unome} foi desbanido, já pode voltar.")
        elif cmd == ".expulsar":
            api("banChatMember", {"chat_id": chat_id, "user_id": uid})
            api("unbanChatMember", {"chat_id": chat_id, "user_id": uid, "only_if_banned": True})
            enviar(chat_id, f"👢 {unome} foi expulso do grupo.")
        elif cmd == ".silenciar":
            api("restrictChatMember", {"chat_id": chat_id, "user_id": uid, "permissions": {"can_send_messages": False}, "until_date": int(time.time()) + 3600})
            enviar(chat_id, f"🔇 {unome} silenciado por 1 hora.")
        elif cmd == ".liberar":
            api("restrictChatMember", {"chat_id": chat_id, "user_id": uid, "permissions": {"can_send_messages": True, "can_send_audios": True, "can_send_documents": True, "can_send_photos": True, "can_send_videos": True, "can_send_video_notes": True, "can_send_voice_notes": True, "can_send_polls": True, "can_send_other_messages": True, "can_add_web_page_previews": True, "can_invite_users": True}})
            enviar(chat_id, f"🔊 {unome} já pode falar outra vez.")
        elif cmd == ".advertir":
            chave = (chat_id, uid)
            avisos[chave] = avisos.get(chave, 0) + 1
            if avisos[chave] >= 3:
                api("banChatMember", {"chat_id": chat_id, "user_id": uid})
                enviar(chat_id, f"⛔ {unome} levou 3 advertências e foi banido.")
            else:
                enviar(chat_id, f"⚠️ {unome}, advertência {avisos[chave]}/3. Respeita as regras.")
        return

    if grupo and re.search(r"(https?://|t\.me/|www\.)", texto):
        if not eh_admin(chat_id, user["id"]):
            api("deleteMessage", {"chat_id": chat_id, "message_id": msg["message_id"]})
            enviar(chat_id, f"⛔ {nome}, links não são permitidos sem permissão de um admin.")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Pesadelo online")
    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = json.loads(self.rfile.read(tamanho) or b"{}")
        if "message" in dados:
            responder(dados["message"])
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *args):
        pass

if __name__ == "__main__":
    url = os.environ.get("RENDER_EXTERNAL_URL", "")
    if url:
        print(api("setWebhook", {"url": url + "/webhook"}))
    porta = int(os.environ.get("PORT", 10000))
    print("Pesadelo online na nuvem...")
    HTTPServer(("0.0.0.0", porta), Handler).serve_forever()
