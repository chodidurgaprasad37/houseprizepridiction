function predictPrice() {

    let area = document.getElementById("area").value
    let rate = document.getElementById("rate").value
    let bhk = document.getElementById("bhk").value
    let location = document.getElementById("location").value
    let status = document.getElementById("status").value

    if (area == "" || rate == "" || location == "") {
        alert("Please fill all fields")
        return
    }

    fetch("http://127.0.0.1:5000/predict_home_price", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            area: area,
            rate: rate,
            bhk: bhk,
            location: location,
            status: status
        })

    })

        .then(response => response.json())

        .then(data => {

            document.getElementById("result").innerHTML =
                "₹ " + data.estimated_price + " Lakh"

        })

}