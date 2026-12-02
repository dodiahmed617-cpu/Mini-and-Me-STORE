import streamlit as st
import re
import datetime

st.set_page_config(page_title="Mini & Me - Store", layout="wide")

# ===== Data =====
products = [
    {"name":"T-shirt 👕","image":"IMG_20261202_132120.jpg","price":250,"season":"summer","sizes":['S','XS','XXS','M','L','XL','2XL','3XL','4XL','5XL','6XL'],"colors":['Black','White','Red','Blue','Green','Yellow','Pink','Purple','Gray','Brown','Beige','Orange']},
    {"name":"Shoes 👞","image":"IMG_20261202_131338.jpg","price":900,"season":"winter","sizes":['36','37','38','39','40','41','42','43','44','45'],"colors":['Black','White','Brown','Beige']},
    {"name":"Bag 👜","image":"IMG_20261202_131323.jpg","price":500,"season":"summer","sizes":['One size'],"colors":['Black','White','Brown','Beige']},
    {"name":"Dress 👗","image":"IMG_20261202_132324.jpg","price":1200,"season":"summer","sizes":['Long','Short'],"colors":['Black','White','Red','Blue','Purple','Grey']},
    {"name":"Scarf 🧣","image":"IMG_20261202_131643.jpg","price":150,"season":"winter","sizes":['Long','Short'],"colors":['Black','White','Red','Blue','Purple','Grey']},
    {"name":"Socks 🧦","image":"IMG_20261202_131655.jpg",
"price":45,"season":"winter","sizes":['Kids','Adult'],"colors":['Black','White','Red','Blue','Purple','Grey']},
    {"name":"Jacket 🧥","image":"IMG_20261202_131612.jpg","price":2000,"season":"winter","sizes":['S','XS','XXS','M','L','XL','2XL'],"colors":['Black','White','Red','Blue','Purple','Grey']},
    {"name":"Trousers 👖","image":"IMG_20261202_131738.jpg","price":400,"season":"winter","sizes":['S','XS','XXS','M','L','XL','2XL','3XL','4XL','5XL','6XL'],"colors":['Black','Dark blue','Off white','Cyan','Midnight','White','Navy']},
    {"name":"Skirts 💃","image":"IMG_20261202_131801.jpg","price":200,"season":"summer","sizes":['S','M','L'],"colors":['Black','Dark blue','Off white','Cyan','Midnight','White','Navy']},
    {"name":"Swimwear 🩱","image":"IMG_20261202_131813.jpg","price":800,"season":"summer","sizes":['Kids','Adult'],"colors":['Black','Indigo']},
    {"name":"Coat 🥼","image":"IMG_20261202_131824.jpg","price":2500,"season":"winter","sizes":['S','M','L','XL','2XL'],"colors":['Black','White','Beige','Grey']},
    {"name":"Shorts 🩳","image":"IMG_20261202_131831.jpg","price":300,"season":"summer","sizes":['S','M','L','XL','2XL'],"colors":['Black','White','Blue','Beige']},
    {"name":"Caps 🧢","image":"IMG_20261202_131839.jpg","price":180,"season":"summer","sizes":['One size'],"colors":['Black','White','Red','Blue']},
    {"name":"Beach Hat 👒","image":"IMG_20261202_131850.jpg","price":220,"season":"summer","sizes":['One size'],"colors":['Beige','White','Black']},
    {"name":"Gloves 🧤","image":"IMG_20261202_131903.jpg","price":120,"season":"winter","sizes":['S','M','L'],"colors":['Black','White','Brown','Grey']},
    {"name":"Work Bag 💼","image":"IMG_20261202_131914.jpg","price":700,"season":"summer","sizes":['One size'],"colors":['Black','Brown','Beige']},
    {"name":"Travel Bag 🧳","image":"IMG_20261202_131927.jpg","price":1500,"season":"summer","sizes":['One size'],"colors":['Black','Brown','Navy']},
    {"name":"Women Wallet 👝","image":"IMG_20261202_131116 - Copy.jpg","price":350,"season":"summer","sizes":['One size'],"colors":['Black','White','Pink','Beige']},
    {"name":"Sunglasses 🕶️","image":"IMG_20261202_131101 - Copy.jpg","price":400,"season":"summer","sizes":['One size'],"colors":['Black','Brown']},
    {"name":"Eyeglasses 👓","image":"IMG_20261202_131034.jpg","price":600,"season":"summer","sizes":['One size'],"colors":['Black','Brown','Transparent']},
    {"name":"Swimming Goggles 🥽","image":"IMG_20261202_131049.jpg","price":300,"season":"summer","sizes":['Kids','Adult'],"colors":['Black','Blue','Pink']},
    {"name":"Heels 👠","image":"IMG_20261202_131005.jpg","price":850,"season":"summer","sizes":['36','37','38','39','40','41'],"colors":['Black','White','Red','Beige']},
    {"name":"Slippers 🩴","image":"IMG_20261202_131020.jpg","price":150,"season":"summer","sizes":['36','37','38','39','40','41','42'],"colors":['Black','White','Pink','Blue']},
    {"name":"Umbrella 🌂","image":"IMG_20261202_131410.jpg","price":250,"season":"winter","sizes":['One size'],"colors":['Black','Red','Blue','Pink']},
]

offer_idx = datetime.datetime.now().weekday() % 10

def get_price(idx):
    return int(products[idx]["price"] * 0.9) if idx == offer_idx else products[idx]["price"]

# ===== Session State =====
if "cart" not in st.session_state: st.session_state.cart = []
if "favorites" not in st.session_state: st.session_state.favorites = set()
if "ratings" not in st.session_state: st.session_state.ratings = {}
if "season" not in st.session_state: st.session_state.season = "normal"
if "fav_only" not in st.session_state: st.session_state.fav_only = False
if "page" not in st.session_state: st.session_state.page = "store"

# ===== Header =====
st.title("MINI & ME")
st.caption("Fashion for You")

total_cart = sum(i["price"] for i in st.session_state.cart)
st.info(f"🛒 Cart: {len(st.session_state.cart)} | Total: {total_cart} EGP  |  🔥 Offer Today: {products[offer_idx]['name']} -10%")

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("❤️ Favorites"): st.session_state.fav_only = True
with col2:
    if st.button("All Products"): st.session_state.fav_only = False
with col3:
    if st.button("Clear Cart 🗑️"): st.session_state.cart = []; st.rerun()
with col4:
    if st.button("Checkout 💳"): st.session_state.page = "checkout"

# ===== Season =====
s1, s2, s3 = st.columns(3)
with s1:
    if st.button("☀️ Summer"): st.session_state.season = "summer"
with s2:
    if st.button("❄️ Winter"): st.session_state.season = "winter"
with s3:
    if st.button("Normal"): st.session_state.season = "normal"

if st.session_state.season == "winter":
    st.snow()
    st.success("❄️ WINTER MODE | 🥶 Snow Falling - Very Cold - Wear Jacket 🧥")
elif st.session_state.season == "summer":
    st.balloons()
    st.warning("☀️ SUMMER MODE | 🏖️ Beach - Sun - Hot - Wear T-shirt 👕")

search = st.text_input("🔍 Search product")

# ===== Store Page =====
if st.session_state.page == "store":
    if st.session_state.fav_only:
        st.subheader(f"❤️ My Favorites - {len(st.session_state.favorites)} items")
        if not st.session_state.favorites:
            st.write("No favorites yet 🤍")

    cols = st.columns(3)
    col_idx = 0

    for idx, p in enumerate(products):
        if st.session_state.fav_only and idx not in st.session_state.favorites: continue
        if search and search.lower() not in p["name"].lower(): continue

        with cols[col_idx % 3]:
            with st.container(border=True):
                heart = "❤️" if idx in st.session_state.favorites else "🤍"
                if st.button(heart, key=f"fav_{idx}"):
                    if idx in st.session_state.favorites:
                        st.session_state.favorites.remove(idx)
                    else:
                        st.session_state.favorites.add(idx)
                        st.toast(f"{p['name']} added to Favorites")
                    st.rerun()

                if idx == offer_idx:
                    st.warning("🔥 -10% TODAY")
                st.caption("❄️ Winter" if p["season"] == "winter" else "☀️ Summer")
                st.header(p["name"].split()[1])
                st.subheader(p["name"])
                try:
                    st.image(p["image"], use_container_width=True)
                except Exception:
                    st.caption(f"Image not found: {p['image']}")
                st.write(f"**{get_price(idx)} EGP**" + (f"  (was {p['price']})" if idx == offer_idx else ""))

                my_rate = st.session_state.ratings.get(idx, 0)
                st.write(f"⭐ {my_rate} / 5" if my_rate else "⭐ No reviews yet")
                rating = st.radio("Rate:", [1,2,3,4,5], horizontal=True, key=f"rate_{idx}", label_visibility="collapsed")
                if st.button("Submit Rate ★", key=f"ratebtn_{idx}"):
                    st.session_state.ratings[idx] = rating
                    st.rerun()

                color = st.selectbox("Color", ["Choose Color"] + p["colors"], key=f"color_{idx}")
                size = st.selectbox("Size", ["Choose Size"] + p["sizes"], key=f"size_{idx}")

                if st.button("Add to Cart 🛒", key=f"add_{idx}"):
                    if size == "Choose Size":
                        st.warning("Please choose size")
                    elif color == "Choose Color":
                        st.warning("Please choose color")
                    else:
                        st.session_state.cart.append({"name":p["name"],"price":get_price(idx),"size":size,"color":color})
                        st.success(f"{p['name']} Added to cart!")
                        st.rerun()
        col_idx += 1

# ===== Checkout Page =====
elif st.session_state.page == "checkout":
    st.header("Checkout 💳")
    if st.button("⬅️ Back to Store"):
        st.session_state.page = "store"; st.rerun()

    if not st.session_state.cart:
        st.warning("Cart is empty!")
    else:
        for i, item in enumerate(st.session_state.cart):
            c1, c2 = st.columns([4,1])
            with c1: st.write(f"{item['name']} - {item['size']} - {item['color']} : {item['price']} EGP")
            with c2:
                if st.button("Remove ❌", key=f"remove_{i}"):
                    st.session_state.cart.pop(i); st.rerun()

        total = sum(i["price"] for i in st.session_state.cart)
        shipping = 0 if total >= 450 else 50
        final = total + shipping
        st.success(f"Shipping: {shipping} | Final: {final} EGP")

        name = st.text_input("Full Name * (4 names)", placeholder="Retaj Ahmed Mohammed Ali")
        phone = st.text_input("Phone * (11 digits)", placeholder="01012345678")
        nid = st.text_input("National ID * (14 digits)", placeholder="30501011234567")
        address = st.text_input("Address *", placeholder="Helwan, Cairo")
        loc = st.text_input("Location Link *", placeholder="Paste Google Maps link")
        st.link_button("📍 Open Google Maps", "https://www.google.com/maps")

        if st.button("Confirm Order ✅", type="primary"):
            if len(name.split()) != 4:
                st.error("Name must be 4 names")
            elif not re.fullmatch(r"01[0-9]{9}", phone):
                st.error("Phone must be 11 digits and start with 01")
            elif not re.fullmatch(r"[0-9]{14}", nid):
                st.error("National ID must be 14 digits")
            elif len(address) < 5:
                st.error("Enter address correctly")
            elif "google.com/maps" not in loc and "maps.app.goo.gl" not in loc:
                st.error("Paste valid Google Maps link")
            else:
                st.success(f"Thank you {name}! Order confirmed! Final: {final} EGP 🎉")
                st.session_state.cart = []
                st.session_state.page = "store"

        if st.button("Cancel Order 🗑️"):
            st.session_state.cart = []
            st.session_state.page = "store"
            st.rerun()
