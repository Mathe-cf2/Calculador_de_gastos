import streamlit as st

st.title("Calculador de gastos invisíveis")
st.subheader("Math CF")

cafe = st.number_input("Café por dia R$", min_value=0.0, step=1.0)
delivery = st.number_input("Delivery por dia R$", min_value=0.0, step=1.0)
transporte = st.number_input("Transporte por dia R$", min_value=0.0, step=1.0)
outros = st.number_input("Outros gastos por dia R$", min_value=0.0, step=1.0)


if st.button("Resolver"):
    valor_diario = cafe + delivery + transporte + outros
    valor_mensal = (cafe + delivery + transporte + outros) * 30
    valor_anual = valor_mensal * 12

    st.subheader("📊 Resultado")

    st.write(f"💰 Gasto diário: R$ {valor_diario:.2f}")
    st.write(f"📅 Gasto mensal: R$ {valor_mensal:.2f}")
    st.write(f"📆 Gasto anual: R$ {valor_anual:.2f}")

    if valor_anual >= 5000:
        st.warning("Já daria para fazer uma viagem ✈️")
    elif valor_anual >= 2000:
        st.info("Valor considerável 💡")
    elif valor_anual > 0:
        st.success("Está controlado ✅")




