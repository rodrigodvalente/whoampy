# WhoAmPy

<p align="center"> 
<img src="./images/menu_image.png" alt="whoampy menu">
</p>

A Python script that automates the search for IP geolocation and checks whether **Tor** is being used or not.

⭐ Feel free to give this project a star if you find it useful!

---

## Overview

With this program you can:

* Enable or disable **Tor**
* Detect whether your connection is using **Tor (SOCKS5h)** or not
* Retrieve your **public IP information**

The script displays:

* Public IP
* Country
* City
* Internet Service Provider (ISP)
* Proxy status (true / false)
* DNS server

It automatically determines if your connection is going through **Tor**, simulating behavior similar to **proxychains**.

<p align="center"> 
<img src="./images/example.png" alt="ip example">
</p>

---

## APIs Used

Three different APIs are used:

1. API to retrieve the **public IP**
2. API to retrieve **IP geolocation and ISP information**
3. API to retrieve **DNS information**

No API key is required.

---

## Programming Language

* Python 3.12

---

## Libraries Used

Libraries listed in `requirements.txt`:

* Requests
* PrettyTable

Standard Python libraries used:

* subprocess
* socket
* os

---

## Installation

Clone the repository:

```bash
git clone https://github.com/rodrigodvalente/whoampy.git
```

Navigate to the project directory:

```bash
cd whoampy
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the script:

```bash
python3 src/main.py
```

---

## Features

* Detects if **Tor is running**
* Automatically routes requests through **SOCKS5h when Tor is active**
* Displays network information in a clean table format
* Works without requiring API keys

---

## License

This project is open source and available under the MIT License.