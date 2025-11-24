import streamlit as st
import matplotlib.pyplot as plt

# ---------------------
# Fungsi Simulasi Stock–Flow
# ---------------------
def simulasi_stock_flow(
    waktu_simulasi=3600,
    dt=1,
    arrival_rate_normal=1/20,
    arrival_rate_busy=1/8,
    start_busy=1200,
    end_busy=2400,
    service_time=15,
    jumlah_kasir=1
):
    queue = 0
    served = 0

    queue_history = []
    served_history = []
    arrival_history = []
    service_history = []

    for t in range(0, waktu_simulasi, dt):

        # Arrival rate by time
        if start_busy <= t <= end_busy:
            arrival_rate = arrival_rate_busy
        else:
            arrival_rate = arrival_rate_normal

        arrival = arrival_rate * dt

        # Service capacity
        service_capacity = jumlah_kasir * (dt / service_time)
        service = min(queue, service_capacity)

        # Update stock
        queue = queue + arrival - service
        served += service

        queue_history.append(queue)
        served_history.append(served)
        arrival_history.append(arrival)
        service_history.append(service)

    return queue_history, served_history, arrival_history, service_history


# ---------------------
# UI Web Streamlit
# ---------------------

st.title("Simulasi Sistem Dinamis Antrian Minimarket pada Jam Sibuk")
st.write("Model Stock–Flow | Sistem Dinamis | Deploy untuk UTS Pemodelan & Simulasi")

# INPUT PARAMETER
st.sidebar.header("Parameter Simulasi")

jumlah_kasir = st.sidebar.slider("Jumlah Kasir", 1, 5, 1)
service_time = st.sidebar.slider("Waktu Pelayanan per Pelanggan (detik)", 5, 60, 15)
arrival_rate_normal = st.sidebar.slider("Interval Kedatangan Normal (detik/pelanggan)", 5, 60, 20)
arrival_rate_busy = st.sidebar.slider("Interval Kedatangan Jam Sibuk (detik/pelanggan)", 3, 30, 8)

# Convert interval → rate
arrival_rate_normal = 1 / arrival_rate_normal
arrival_rate_busy = 1 / arrival_rate_busy

# Run Simulation
queue, served, arrival, service = simulasi_stock_flow(
    arrival_rate_normal=arrival_rate_normal,
    arrival_rate_busy=arrival_rate_busy,
    jumlah_kasir=jumlah_kasir,
    service_time=service_time
)

st.subheader("Grafik Jumlah Pelanggan dalam Antrian (Stock)")
fig1 = plt.figure(figsize=(10, 4))
plt.plot(queue)
plt.xlabel("Waktu (detik)")
plt.ylabel("Jumlah Pelanggan")
plt.title("Stock: Antrian Pelanggan")
plt.grid(True)
st.pyplot(fig1)

st.subheader("Flow: Arrival vs Service")
fig2 = plt.figure(figsize=(10, 4))
plt.plot(arrival, label="Arrival")
plt.plot(service, label=f"Service ({jumlah_kasir} kasir)")
plt.legend()
plt.grid(True)
st.pyplot(fig2)

st.success("Simulasi selesai! Aplikasi siap untuk di-deploy ke Streamlit Cloud.")
