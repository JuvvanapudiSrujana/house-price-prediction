function predictPrice() {

    const overall_qual = document.getElementById("overall_qual").value;
    const gr_liv_area = document.getElementById("gr_liv_area").value;
    const garage_cars = document.getElementById("garage_cars").value;
    const total_bsmt_sf = document.getElementById("total_bsmt_sf").value;

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            overall_qual: overall_qual,
            gr_liv_area: gr_liv_area,
            garage_cars: garage_cars,
            total_bsmt_sf: total_bsmt_sf
        })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerText =
            "Predicted Price: $ " + data.price;
    });
}
