"""TecnoShop — aplicación web propia bajo prueba (SUT) para el curso de Testing.

Tema: tienda de tecnología y servicio técnico (basada en las Historias de Usuario
TecnoShop del estudiante Dalton Daniel Pinto Zapana). Independiente del proyecto
CodeLab del informe de referencia.

Implementada con la biblioteca estándar de Python: sin dependencias externas,
sin base de datos externa y servible desde el mismo servidor del panel (o en
puerto propio mediante sut/server.py).
"""

from __future__ import annotations

import html
import json
import re
import secrets
from http import HTTPStatus
from urllib.parse import parse_qs, urlparse

USUARIOS = {
    "standard_user": {"clave": "secret_sauce", "nombre": "Dalton Pinto", "rol": "Cliente", "bloqueado": False},
    "locked_out_user": {"clave": "secret_sauce", "nombre": "Usuario Bloqueado", "rol": "Cliente", "bloqueado": True},
    "admin": {"clave": "admin123", "nombre": "Administrador", "rol": "Administrador", "bloqueado": False},
}

PRODUCTOS = [
    {"id": 1, "slug": "laptop-pro", "title": "Laptop Pro 14", "precio": 799.00, "categoria": "Laptops", "userId": 1, "icono": "💻"},
    {"id": 2, "slug": "mouse-gamer", "title": "Mouse Gamer RGB", "precio": 25.50, "categoria": "Periféricos", "userId": 1, "icono": "🖱️"},
    {"id": 3, "slug": "teclado-mecanico", "title": "Teclado Mecánico", "precio": 49.90, "categoria": "Periféricos", "userId": 1, "icono": "⌨️"},
    {"id": 4, "slug": "audifonos-bt", "title": "Audífonos Bluetooth", "precio": 7.99, "categoria": "Audio", "userId": 1, "icono": "🎧"},
    {"id": 5, "slug": "monitor-24", "title": 'Monitor LED 24"', "precio": 159.00, "categoria": "Pantallas", "userId": 1, "icono": "🖥️"},
    {"id": 6, "slug": "celular-android", "title": "Celular Android X", "precio": 299.00, "categoria": "Celulares", "userId": 1, "icono": "📱"},
]

SESIONES: dict[str, dict] = {}
PEDIDOS: list[dict] = []
SOLICITUDES: list[dict] = []

CSS = """
:root{--azul:#1f4e79;--claro:#deeaf6;--fondo:#f4f6f9;--texto:#1d2733;--ok:#1e8449;--error:#c0392b}
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;color:var(--texto);background:var(--fondo);line-height:1.5}
header{background:var(--azul);color:#fff;padding:16px 24px;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.logo{font-size:1.35rem;font-weight:bold;letter-spacing:.5px}.logo small{display:block;font-size:.72rem;opacity:.85;font-weight:normal}
.header-right{display:flex;align-items:center;gap:16px}
a{color:var(--azul);text-decoration:none}a:hover{text-decoration:underline}
.cart-link{background:#fff;color:var(--azul);padding:8px 14px;border-radius:8px;font-weight:bold;display:inline-flex;gap:8px;align-items:center}
.badge{background:#e67e22;color:#fff;border-radius:12px;padding:1px 8px;font-size:.82rem}
main{max-width:1050px;margin:22px auto;padding:0 18px 50px}
.card{background:#fff;border:1px solid #d5dde6;border-radius:10px;padding:22px;box-shadow:0 2px 6px rgba(0,0,0,.06)}
.login-card{max-width:420px;margin:38px auto}
h1,h2{color:var(--azul);margin-top:0}h1{font-size:1.7rem}
label{display:block;font-weight:bold;margin:12px 0 4px;font-size:.9rem}
input,select,textarea,button{font:inherit;padding:10px 12px;border-radius:7px;border:1px solid #b8c4d2}
input,select,textarea{width:100%;background:#fff}
button,.btn{background:var(--azul);color:#fff;border:0;padding:10px 18px;border-radius:7px;cursor:pointer;font-weight:bold;display:inline-block;text-align:center}
button:hover,.btn:hover{filter:brightness(1.12)}
.btn-secondary{background:#eef3f9;color:var(--azul);border:1px solid #c7d6e6}
.error{background:#fdecea;border:1px solid #f5b7b1;color:var(--error);padding:10px 12px;border-radius:7px;margin-bottom:14px}
.ok{background:#eafaf1;border:1px solid #a9dfbf;color:var(--ok);padding:10px 12px;border-radius:7px;margin-bottom:14px}
.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}
.product{background:#fff;border:1px solid #d5dde6;border-radius:10px;padding:16px;display:flex;flex-direction:column;justify-content:space-between}
.product .icono{font-size:2.2rem;text-align:center;margin:6px 0}
.product h3{font-size:1rem;margin:6px 0;color:var(--texto)}
.precio{font-weight:bold;color:var(--azul);font-size:1.12rem}
.cat{font-size:.78rem;color:#667;text-transform:uppercase;letter-spacing:.6px}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden}
th,td{padding:10px 12px;border-bottom:1px solid #e3e9f0;text-align:left}th{background:var(--claro);color:var(--azul)}
.muted{color:#667;font-size:.88rem}.footer{text-align:center;color:#667;font-size:.82rem;padding:16px}
#loading{display:none;text-align:center;padding:26px;font-weight:bold;color:var(--azul)}
.figcaption{display:none;background:#fff;padding:6px;text-align:center;border:1px solid #d5dde6}
.figure{border:1px dashed #9fb6ce;padding:14px;text-align:center;background:#fff;border-radius:8px}
.figure:hover .figcaption,.figure .figcaption:hover{display:block}
nav.links{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;font-size:.9rem}
"""
JS = """
function addToCart(slug){fetch('/sut/api/cart/add?slug='+encodeURIComponent(slug),{method:'POST'}).then(()=>location.reload());}
function removeFromCart(slug){fetch('/sut/api/cart/remove?slug='+encodeURIComponent(slug),{method:'POST'}).then(()=>location.reload());}
function changeSort(){location.href='/sut/productos?orden='+document.querySelector('.product_sort_container').value;}
function startLoad(){document.getElementById('loading').style.display='block';setTimeout(()=>{document.getElementById('loading').style.display='none';document.getElementById('finish').innerHTML='<h4>Hello World!</h4>';document.getElementById('finish').style.display='block';},2000);}
"""


def money(v: float) -> str:
    return f"${v:.2f}"


def e(v) -> str:
    return html.escape(str(v))


def get_session(handler, create: bool = False) -> dict | None:
    cookie = handler.headers.get("Cookie", "")
    m = re.search(r"sut_session=([A-Za-z0-9_]+)", cookie)
    sid = m.group(1) if m else None
    if sid and sid in SESIONES:
        return SESIONES[sid]
    if create:
        sid = secrets.token_hex(12)
        SESIONES[sid] = {"usuario": None, "items": {}}
        return SESIONES[sid]
    return None


def cart_count(ses: dict | None) -> int:
    return sum((ses or {}).get("items", {}).values())


def page(title: str, body: str, ses: dict | None, extra: str = "") -> tuple[int, str, bytes]:
    count = cart_count(ses)
    badge = f'<span class="badge shopping_cart_badge" data-test="shopping-cart-badge">{count}</span>' if count else ""
    user = ses.get("usuario") if ses else None
    header = f"""
    <header>
      <div class="logo">TecnoShop <small>Tienda de tecnología y servicio técnico · SUT propio</small></div>
      <div class="header-right">
        <a class="cart-link shopping_cart_link" data-test="shopping-cart-link" href="/sut/carrito">Carrito {badge}</a>
        {'<span>'+e(user)+'</span> <a href="/sut/logout">Salir</a>' if user else '<a href="/sut/">Ingresar</a>'}
      </div>
    </header>"""
    doc = (
        f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'>"
        f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{e(title)} · TecnoShop</title><style>{CSS}</style></head><body>"
        f"{header}<main>{body}</main>"
        f"<footer class='footer'>TecnoShop · Proyecto de Testing y Automatización · Dalton Daniel Pinto Zapana</footer>"
        f"<script>{JS}</script>{extra}</body></html>"
    )
    return HTTPStatus.OK, "text/html; charset=utf-8", doc.encode("utf-8")


def redirect(location: str, set_cookie: str | None = None) -> tuple[int, str, bytes]:
    headers = {"Location": location}
    if set_cookie:
        headers["Set-Cookie"] = set_cookie
    return HTTPStatus.FOUND, headers, b""


def login_body(error: str = "") -> str:
    err = f'<div class="error" data-test="error">{e(error)}</div>' if error else ""
    return f"""
    <div class="card login-card">
      <h1 class="login_logo">Iniciar sesión</h1>
      {err}
      <form method="POST" action="/sut/login">
        <label for="user-name">Usuario</label>
        <input id="user-name" name="usuario" type="text" placeholder="Usuario" autocomplete="off">
        <label for="password">Clave</label>
        <input id="password" name="clave" type="password" placeholder="Clave">
        <div style="margin-top:18px"><button id="login-button" data-test="login-button" type="submit">Login</button></div>
      </form>
      <p class="muted" style="margin-top:16px">Usuarios de prueba: <b>standard_user / secret_sauce</b> (cliente),
        <b>locked_out_user / secret_sauce</b> (bloqueado), <b>admin / admin123</b>.</p>
      <nav class="links"><a href="/sut/productos">Ver catálogo</a> ·
        <a href="/sut/locators">Laboratorio de localizadores</a> ·
        <a href="/sut/dynamic">Carga dinámica</a></nav>
    </div>"""


def productos_body(ses: dict | None, orden: str = "az") -> str:
    items = list(PRODUCTOS)
    if orden == "lohi":
        items.sort(key=lambda p: p["precio"])
    elif orden == "hilo":
        items.sort(key=lambda p: -p["precio"])
    elif orden == "za":
        items.sort(key=lambda p: p["title"].lower(), reverse=True)
    else:
        items.sort(key=lambda p: p["title"].lower())
    opts = [("az", "Name (A to Z)"), ("za", "Name (Z to A)"),
            ("lohi", "Price (low to high)"), ("hilo", "Price (high to low)")]
    options = "".join(
        f'<option value="{v}" {"selected" if v == orden else ""}>{lbl}</option>' for v, lbl in opts
    )
    cards = []
    for p in items:
        slug = p["slug"]
        if ses and slug in ses["items"]:
            action = (f'<form method="POST" action="/sut/cart/remove">'
                      f'<input type="hidden" name="slug" value="{slug}">'
                      f'<button id="remove-{slug}" class="btn-secondary" type="submit">Remove</button></form>')
        else:
            action = (f'<form method="POST" action="/sut/cart/add">'
                      f'<input type="hidden" name="slug" value="{slug}">'
                      f'<button id="add-to-cart-{slug}" type="submit">Add to cart</button></form>')
        cards.append(f"""
        <div class="product" data-test="inventory-item">
          <div class="icono">{p['icono']}</div>
          <div class="cat">{e(p['categoria'])}</div>
          <h3 class="inventory_item_name">{e(p['title'])}</h3>
          <div class="precio inventory_item_price">{money(p['precio'])}</div>
          <div style="margin-top:12px">{action}</div>
        </div>""")
    return f"""
    <div class="bar">
      <span class="title" data-test="title">Products</span>
      <label style="margin:0;display:flex;align-items:center;gap:8px">Ordenar:
        <select class="product_sort_container" data-test="product-sort-container" onchange="changeSort()">{options}</select>
      </label>
    </div>
    <div class="grid">{''.join(cards)}</div>
    <nav class="links" style="margin-top:20px"><a href="/sut/locators">Laboratorio de elementos</a> ·
      <a href="/sut/dynamic">Carga dinámica (esperas)</a> · <a href="/sut/servicio">Solicitud de servicio técnico</a></nav>"""


def carrito_body(ses: dict | None) -> str:
    ses = ses or {"items": {}}
    filas = []
    total = 0.0
    for slug, qty in ses["items"].items():
        p = next((x for x in PRODUCTOS if x["slug"] == slug), None)
        if not p:
            continue
        total += p["precio"] * qty
        filas.append(f"<tr><td>{e(p['title'])}</td><td>{qty}</td><td>{money(p['precio'])}</td>"
                     f"<td><form method='POST' action='/sut/cart/remove'><input type='hidden' name='slug' value='{slug}'>"
                     f"<button id='remove-{slug}' class='btn-secondary' type='submit'>Remove</button></form></td></tr>")
    if not filas:
        filas.append("<tr><td colspan='4' class='muted'>Su carrito está vacío.</td></tr>")
    return f"""
    <h1>Carrito de compras</h1>
    <div class="card"><table><thead><tr><th>Producto</th><th>Cant.</th><th>Precio</th><th>Acción</th></tr></thead>
    <tbody>{''.join(filas)}</tbody></table>
    <div class="bar" style="margin-top:16px"><strong>Total: {money(total)}</strong>
      <div><a class="btn btn-secondary" href="/sut/productos">Continue shopping</a>
      {'<a id="checkout" class="btn" href="/sut/checkout">Checkout</a>' if ses['items'] else ''}</div></div></div>"""


def checkout_body(ses: dict | None, step: str = "datos", datos: dict | None = None) -> str:
    ses = ses or {"items": {}}
    total = sum(next((p["precio"] for p in PRODUCTOS if p["slug"] == s), 0.0) * q
                for s, q in ses["items"].items())
    if step == "confirmacion":
        return f"""<div class="card"><h1 class="complete-header" data-test="complete-header">Thank you for your order!</h1>
          <p>Su pedido de Tecnología ha sido registrado correctamente. Total pagado: <b>{money(total)}</b>.</p>
          <a class="btn" href="/sut/productos">Volver al catálogo</a></div>"""
    if step == "resumen":
        d = datos or {}
        return f"""<div class="card"><h1>Resumen del pedido</h1>
          <p>Envío para <b>{e(d.get('first-name',''))} {e(d.get('last-name',''))}</b> · Código postal: {e(d.get('postal-code',''))}</p>
          <p>Total: <b>{money(total)}</b></p>
          <form method="POST" action="/sut/checkout/finalizar"><button id="finish" type="submit">Finish</button></form></div>"""
    return f"""<div class="card"><h1>Datos de envío</h1>
      <form method="POST" action="/sut/checkout/resumen">
        <label for="first-name">Nombre</label><input id="first-name" name="first-name" required>
        <label for="last-name">Apellido</label><input id="last-name" name="last-name" required>
        <label for="postal-code">Código postal</label><input id="postal-code" name="postal-code" required>
        <div style="margin-top:18px"><button id="continue" type="submit">Continue</button></div>
      </form></div>"""


def locators_body() -> str:
    return """
    <h1>Laboratorio de elementos web</h1>
    <div class="card">
      <h2>Lista desplegable y casillas</h2>
      <label for="dropdown">Seleccione una opción</label>
      <select id="dropdown" name="orden"><option value="1">Option 1</option><option value="2">Option 2</option><option value="3">Option 3</option></select>
      <div id="checkboxes" style="margin-top:16px">
        <label><input type="checkbox" name="c1"> Casilla 1</label>
        <label><input type="checkbox" name="c2" checked> Casilla 2</label>
      </div>
      <h2 style="margin-top:24px">Hover (pasar el mouse)</h2>
      <div class="figure">Pase el mouse sobre esta tarjeta<div class="figcaption">Servicio técnico disponible</div></div>
      <h2 style="margin-top:24px">Localizadores relativos</h2>
      <div id="menu-lateral" style="display:inline-block;padding:8px;background:#deeaf6;border-radius:6px">☰ Menú</div>
      <div style="display:inline-block;padding:8px;margin:0 120px;font-weight:bold">TecnoShop</div>
      <div id="carrito-relativo" style="display:inline-block;padding:8px;background:#deeaf6;border-radius:6px">🛒 Carrito</div>
      <nav class="links"><a href="/sut/productos">Ver catálogo</a> · <a href="/sut/dynamic">Ir a carga dinámica</a> ·
        <a href="/sut/servicio">Solicitar servicio técnico</a></nav>
    </div>"""


def dynamic_body(modo: str = "visible") -> str:
    if modo == "oculto":
        return """<h1>Elemento no interactuable</h1>
    <div class="card"><p>El botón Finish permanece oculto.</p>
      <div id="start"><button type="button" onclick="startLoad()">Start</button></div>
      <div id="loading">Cargando…</div>
      <div id="finish" style="display:none"><h4>Hello World!</h4></div>
    </div>"""
    return """<h1>Carga dinámica (esperas)</h1>
    <div class="card"><p>El mensaje se inserta en el DOM 2 segundos después de pulsar el botón.</p>
      <div id="start"><button type="button" onclick="startLoad()">Start</button></div>
      <div id="loading">Cargando…</div>
      <div id="finish"></div>
    </div>"""


def servicio_body(ses: dict | None, mensaje: str = "") -> str:
    ok = f'<div class="ok">{e(mensaje)}</div>' if mensaje else ""
    return f"""<h1>Solicitud de servicio técnico</h1><div class="card">{ok}
      <form method="POST" action="/sut/servicio">
        <label for="equipo">Equipo</label><input id="equipo" name="equipo" required>
        <label for="descripcion">Descripción de la falla</label><textarea id="descripcion" name="descripcion" rows="3" required></textarea>
        <div style="margin-top:14px"><button type="submit">Enviar solicitud</button></div>
      </form>
      <p class="muted">Solicitudes registradas en esta sesión: {len(SOLICITUDES)}</p></div>"""


def handle(handler, method: str, path: str, body_bytes: bytes) -> tuple:
    """Devuelve (status, headers|content_type, bytes) para una petición /sut/*."""
    parsed = urlparse(path)
    route = parsed.path[len("/sut"):] or "/"
    params = parse_qs(parsed.query)
    form = {k: v[0] for k, v in parse_qs(body_bytes.decode("utf-8", errors="replace")).items()}
    ses = get_session(handler)

    # ---------------- API REST (semanas 5 y 6) ----------------
    if route.startswith("/api/"):
        def js(status, obj):
            return status, "application/json; charset=utf-8", json.dumps(obj, ensure_ascii=False).encode("utf-8")

        if route == "/api/productos" and method == "GET":
            return js(HTTPStatus.OK, PRODUCTOS)
        m = re.fullmatch(r"/api/productos/(\d+)", route)
        if m and method == "GET":
            pid = int(m.group(1))
            p = next((x for x in PRODUCTOS if x["id"] == pid), None)
            return js(HTTPStatus.OK, p) if p else js(HTTPStatus.NOT_FOUND, {"error": "Producto no encontrado"})
        m = re.fullmatch(r"/api/usuarios/(\d+)", route)
        if m and method == "GET":
            uid = int(m.group(1))
            return js(HTTPStatus.OK, {"id": uid, "nombre": "Dalton Pinto", "rol": "Cliente"})
        if route == "/api/pedidos" and method == "POST":
            pedido = {"id": len(PEDIDOS) + 1, "items": (ses or {}).get("items", {}), "estado": "registrado"}
            PEDIDOS.append(pedido)
            return js(HTTPStatus.CREATED, pedido)
        if m and method == "DELETE":
            return js(HTTPStatus.OK, {"eliminado": int(m.group(1))})
        if route == "/api/cart/add" and method == "POST":
            slug = (params.get("slug") or [form.get("slug", "")])[0]
            ses = get_session(handler, create=True)
            if slug in [p["slug"] for p in PRODUCTOS]:
                ses["items"][slug] = ses["items"].get(slug, 0) + 1
            return redirect("/sut/productos")
        if route == "/api/cart/remove" and method == "POST":
            slug = (params.get("slug") or [form.get("slug", "")])[0]
            if ses:
                ses["items"].pop(slug, None)
            return redirect("/sut/productos")
        return js(HTTPStatus.NOT_FOUND, {"error": "Endpoint no encontrado"})

    # ---------------- Páginas y acciones ----------------
    if route == "/" and method == "GET":
        return page("Iniciar sesión", login_body(), ses)
    if route == "/login" and method == "POST":
        u = form.get("usuario", "")
        c = form.get("clave", "")
        if not u:
            return page("Iniciar sesión", login_body("Epic sadface: Username is required"), ses)
        if not c:
            return page("Iniciar sesión", login_body("Epic sadface: Password is required"), ses)
        usuario = USUARIOS.get(u)
        if not usuario or usuario["clave"] != c:
            return page("Iniciar sesión", login_body("Epic sadface: Username and password do not match any user in this service"), ses)
        if usuario["bloqueado"]:
            return page("Iniciar sesión", login_body("Epic sadface: Sorry, this user has been locked out."), ses)
        ses = get_session(handler, create=True)
        ses["usuario"] = u
        sid = [k for k, v in SESIONES.items() if v is ses][0]
        return redirect("/sut/productos", f"sut_session={sid}; Path=/; HttpOnly")
    if route == "/logout":
        if ses:
            for k, v in list(SESIONES.items()):
                if v is ses:
                    del SESIONES[k]
        return redirect("/sut/", "sut_session=; Path=/; Max-Age=0")
    if route == "/productos" and method == "GET":
        return page("Products", productos_body(ses, params.get("orden", ["az"])[0]), ses)
    if route == "/cart/add" and method == "POST":
        ses = get_session(handler, create=True)
        slug = form.get("slug", "")
        if slug in [p["slug"] for p in PRODUCTOS]:
            ses["items"][slug] = ses["items"].get(slug, 0) + 1
        return redirect("/sut/productos")
    if route == "/cart/remove" and method == "POST":
        if ses:
            ses["items"].pop(form.get("slug", ""), None)
        return redirect("/sut/productos")
    if route == "/carrito" and method == "GET":
        return page("Carrito", carrito_body(ses), ses)
    if route == "/checkout" and method == "GET":
        return page("Checkout", checkout_body(ses, "datos"), ses)
    if route == "/checkout/resumen" and method == "POST":
        return page("Resumen", checkout_body(ses, "resumen", form), ses)
    if route == "/checkout/finalizar" and method == "POST":
        PEDIDOS.append({"id": len(PEDIDOS) + 1, "items": dict((ses or {}).get("items", {})), "estado": "confirmado"})
        if ses:
            ses["items"].clear()
        return page("Pedido confirmado", checkout_body(ses, "confirmacion"), ses)
    if route == "/locators" and method == "GET":
        return page("Laboratorio de elementos", locators_body(), ses)
    if route == "/dynamic" and method == "GET":
        return page("Carga dinámica", dynamic_body(), ses)
    if route == "/dynamic/1" and method == "GET":
        return page("Elemento oculto", dynamic_body("oculto"), ses)
    if route == "/dynamic/2" and method == "GET":
        return page("Carga dinámica", dynamic_body(), ses)
    if route == "/servicio" and method == "GET":
        return page("Servicio técnico", servicio_body(ses), ses)
    if route == "/servicio" and method == "POST":
        SOLICITUDES.append({"equipo": form.get("equipo", ""), "descripcion": form.get("descripcion", "")})
        return page("Servicio técnico", servicio_body(ses, "Solicitud registrada correctamente."), ses)

    return HTTPStatus.NOT_FOUND, "text/html; charset=utf-8", f"<h1>404</h1><p>Ruta {e(route)} no encontrada</p>".encode("utf-8")
