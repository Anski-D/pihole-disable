const pathStatusDns = "/dns/status";
const pathStatusClient = "/client/";
const pathInfoClient = "/info/client";
let ipAddress;
let updateIpAddress = appendIpAddress;
let nextIpAddressChange = removeIpAddress;

window.onload = async function() {
    ipAddress = await getClientIp()
    const deviceCheck = document.getElementById("device")
    if (deviceCheck) { deviceCheck.onclick = await updateLinkHref; }
    await updateIpText();
    await updatePiholeInfo();
    setInterval(updatePiholeInfo, 5000);
}

async function updateLinkHref() {
    const links = document.getElementsByClassName("link-disable");
    for (const link of links) {
        link.href = await updateIpAddress(link.href)
    }
    [updateIpAddress, nextIpAddressChange] = [nextIpAddressChange, updateIpAddress]
}

async function appendIpAddress(text) { return text + "/" + ipAddress; }

async function removeIpAddress(text) { return text.replace("/" + ipAddress, "") ; }

async function fetchResponse(path) {
    const response = await fetch(path);
    return await response.json();
}

async function getClientIp() {
    const clientInfo = await fetchResponse(piholeUrl + pathInfoClient)
    for (const element of clientInfo["headers"]) {
        if (element["name"] === "X-Real-IP") {
            return element["value"]
        }
    }
}

async function updateIpText() {
    let element = document.getElementById("client-ip");
    if (element) { element.innerText = `(${ipAddress})`; }
    element = document.getElementById("ip-addr");
    if (element) { element.value = ipAddress; }
}

async function updateStatus(statusInfo, timerTextId, statusTextId) {
    const element = document.getElementById(timerTextId);
    if (!statusInfo["blocking"]) {
        await updateStatusText("disabled", statusTextId);
            if (element) {
                if (statusInfo["timer"] > 0) {
                    element.innerText = ` for ${Math.round(statusInfo["timer"])} seconds`;
                    if (statusTextId === "status-text-client") {
                        element.innerHTML += ` <a id="cancel-link" href="/enable/${ipAddress}">[cancel]</a>`;
                    }
                }
                else {
                    element.innerText = "";
                }
            }
    } else {
        await updateStatusText("enabled", statusTextId);
        if (element) { element.innerText = ""; }
    }
}

async function updateStatusText(text, statusTextId) {
    const element = document.getElementById(statusTextId);
    if (element) {
        element.innerText = text;
        element.className = text;
    }
}

async function updatePiholeInfo() {
    const statusInfoDns = await fetchResponse(apiUrl + pathStatusDns)
    const statusInfoClient = await fetchResponse(apiUrl + pathStatusClient + `${ipAddress}/status`)

    if (!statusInfoDns["blocking"]) {
        statusInfoClient["blocking"] = false
        statusInfoClient["timer"] = 0
    }

    await updateStatus(statusInfoDns, "timer-text-main", "status-text-main");
    await updateStatus(statusInfoClient, "timer-text-client", "status-text-client");
}
