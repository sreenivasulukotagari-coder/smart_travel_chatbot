let step = 0;
let trip = "";
let state = "";
let placesData = {};
let totalCost = 0;

function bot(msg){
    chat.innerHTML += `<div class="bot">${msg}</div>`;
}
function user(msg){
    chat.innerHTML += `<div class="user">${msg}</div>`;
}

bot("👋 Welcome to Smart Travel Guide!");
bot("Which trip are you planning? (Family / Friends / Elder)");

function send(){
    let text = input.value.trim();
    if(!text) return;
    user(text);
    input.value = "";

    if(step === 0){
        trip = text;
        bot("Enter your state:");
        step++;
    }
    else if(step === 1){
        state = text;
        bot("Preparing your travel plan...");
        fetch("/get_plan",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({trip,state})
        })
        .then(res => res.json())
        .then(data => {
            placesData = data.places;
            totalCost = data.total;

            let list = "<b>Recommended Places & Cost:</b><br>";
            for(let p in placesData){
                list += `${p} - ₹${placesData[p]}<br>`;
            }
            bot(list);
            bot(`💰 Total Estimated Cost: ₹${totalCost}`);
            bot(`<button onclick="download()">Download Receipt (PDF)</button>`);
        });
        step++;
    }
}

function download(){
    fetch("/receipt",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({trip,state,places:placesData,total:totalCost})
    })
    .then(res => res.blob())
    .then(blob => {
        let a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "travel_receipt.pdf";
        a.click();
    });
}

function voice(){
    let r = new webkitSpeechRecognition();
    r.lang = "en-IN";
    r.onresult = e => input.value = e.results[0][0].transcript;
    r.start();
}