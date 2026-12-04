# ☁️ CCD Week 4 Lab Guide (Cross-Platform Edition)
## PaaS — Exploration & Deployment of WCF C# Web Services on AWS Elastic Beanstalk

**Module:** Cloud Computing Development (Level 6 · CRN 17561)  
**Institution:** Leeds Beckett University · Delivered at The British College Nepal  
**Platforms Supported:** macOS (Apple Silicon & Intel) · Windows · Linux  

---

## 🎯 Lab Objectives
By the end of this lab, you will:
1. Explore a C# **WCF Service Contract** (`IService1.cs` & `Service1.cs`) using `.NET 8` + `CoreWCF` (no Visual Studio required).
2. Inspect the generated **WSDL** contract and understand how **HTTP health checks** (`default.html`) work on cloud load balancers.
3. Test SOAP XML operations (`Add`, `Subtract`, `Multiply`, `Divide`) using **Postman**.
4. Run a separate **C# WCF Client** (`ClientCalc`) that calls the service remotely.
5. Package and deploy the web service to **AWS Elastic Beanstalk** (PaaS on Linux) and call it live over the internet.

> [!NOTE]
> **Why This Works on Mac, Windows, and Linux:** Classic `.NET Framework 4.8` and Visual Studio's AWS Toolkit only run on Windows. This updated lab uses **`.NET 8` + `CoreWCF`** (Microsoft's cross-platform WCF implementation) and deploys directly via **AWS Elastic Beanstalk Console**, keeping 100% of the WCF, WSDL, SOAP, and PaaS concepts intact.

---

## 📋 Before You Start (5 Mins)
Make sure you have:
1. **.NET 8 SDK** (or newer) installed — verify in terminal:
   ```bash
   dotnet --version
   ```
   *(If not installed, download from [dotnet.microsoft.com/download/dotnet/8.0](https://dotnet.microsoft.com/en-us/download/dotnet/8.0).)*
2. **VS Code** (or any code editor).
3. **Postman** desktop app ([postman.com/downloads](https://www.postman.com/downloads/)).
4. **AWS Account** (Free Tier).
5. Download and unzip **`WcfCalc-Starter.zip`**, then open the `WcfCalc` folder in VS Code.

Your folder contains:
```text
├── WcfCalc.sln
├── ServiceCalc/                  ← The C# WCF Web Service
│   ├── IService1.cs              ← [ServiceContract] interface (Add, Subtract, Multiply, Divide)
│   ├── Service1.cs               ← Implementation of IService1
│   ├── Program.cs                ← CoreWCF host + WSDL + static files
│   ├── Procfile                  ← Tells AWS Elastic Beanstalk how to start the app
│   └── wwwroot/default.html      ← HTTP 200 health-check page for AWS Load Balancer
├── ClientCalc/                   ← The C# Console Client
│   ├── IService1.cs              ← Shared contract for WCF ChannelFactory
│   └── Program.cs                ← Prompts for URL and two numbers, calls all 4 operations
└── postman/
    └── WcfServiceCalc.postman_collection.json
```

---

## 🔍 Task 1: Explore & Run the WCF Web Service Locally (15 Mins)

### Step 1.1: Inspect the Service Contract and Health-Check Page
Open these three files in VS Code and notice how they map to WCF architecture:
1. **`ServiceCalc/IService1.cs`**: Defines `[ServiceContract]` and four `[OperationContract]` methods (`Add`, `Subtract`, `Multiply`, `Divide`).
2. **`ServiceCalc/Service1.cs`**: Implements those four arithmetic methods.
3. **`ServiceCalc/wwwroot/default.html`**: A simple static page served at `/` returning `HTTP 200 OK`. Cloud load balancers (such as AWS Elastic Beanstalk) periodically send `GET /` requests to verify your instance is healthy.

### Step 1.2: Start the Web Service
Open a terminal in the project root folder and run:
```bash
dotnet run --project ServiceCalc
```
You should see output ending with:
```text
Now listening on: http://localhost:5000
```
Leave this terminal running!

### Step 1.3: Verify Health Check & WSDL in Your Browser
1. Open **`http://localhost:5000/`** → You should see the **Calculator WCF Web Service is Running** health-check page.
2. Open **`http://localhost:5000/Service1.svc?wsdl`** → You should see the XML **WSDL** document describing `IService1`, its operations (`Add`, `Subtract`, `Multiply`, `Divide`), and its SOAP binding.

---

## 🧪 Task 2: Test the SOAP Service with Postman (10 Mins)

1. Open **Postman** → click **Import** → select `postman/WcfServiceCalc.postman_collection.json`.
2. Expand the imported collection **CCD Week 4 - WCF Calculator (SOAP)**:
   - Run **1. Health Check (default.html)** → expect `200 OK`.
   - Run **2. View WSDL Contract** → expect XML WSDL response.
   - Run **3. SOAP - Add (12 + 8)** → inspect the **Headers** (`Content-Type: text/xml; charset=utf-8` and `SOAPAction: "http://tempuri.org/IService1/Add"`), **Body**, and the XML response containing `<AddResult>20</AddResult>`.
3. Also run **Subtract**, **Multiply**, and **Divide**, and try changing `<tem:n1>` and `<tem:n2>` values.

---

## 💻 Task 3: Run the C# Client Against Localhost (10 Mins)

Open a **second terminal** (keep `ServiceCalc` running in the first terminal) and run:
```bash
dotnet run --project ClientCalc
```

When prompted:
1. **Enter service URL:** Press **Enter** to accept the default `http://localhost:5000/Service1.svc`.
2. **Enter value 1:** Type `15` and press Enter.
3. **Enter value 2:** Type `3` and press Enter.

Expected output:
```text
Calling http://localhost:5000/Service1.svc ...
Add(15, 3)      = 18
Subtract(15, 3) = 12
Multiply(15, 3) = 45
Divide(15, 3)   = 5
```

You may now press `Ctrl+C` in the first terminal to stop the local `ServiceCalc` server.

---

## ☁️ Task 4: Deploy to AWS Elastic Beanstalk PaaS (30 Mins)

Instead of manually provisioning a VM, installing .NET, and configuring Nginx (IaaS), **AWS Elastic Beanstalk (PaaS)** automatically provisions the server, runtime, and public URL from a single `.zip` file.

### Step 4.1: Publish & Zip the Application
Run these commands from the project root folder:

**On macOS / Linux:**
```bash
rm -rf publish servicecalc-eb.zip
dotnet publish ServiceCalc/ServiceCalc.csproj -c Release -o publish
cd publish && zip -r ../servicecalc-eb.zip . && cd ..
```

**On Windows (PowerShell):**
```powershell
Remove-Item -Recurse -Force publish, servicecalc-eb.zip -ErrorAction SilentlyContinue
dotnet publish ServiceCalc/ServiceCalc.csproj -c Release -o publish
Compress-Archive -Path publish\* -DestinationPath servicecalc-eb.zip
```

> [!IMPORTANT]
> **Critical Check:** Make sure `Procfile` and `ServiceCalc.dll` are at the **top level** inside `servicecalc-eb.zip` (not inside a nested `publish/` folder). That is why you run `zip` from *inside* `publish/` or use `publish\*`.

### Step 4.2: Create the Elastic Beanstalk Environment in AWS Console
1. Sign in to the **AWS Management Console** and search for **Elastic Beanstalk**.
2. Click **Create application** (or **Create environment**).
3. **Step 1 — Configure environment:**
   - **Environment tier:** `Web server environment`
   - **Application name:** `wcf-calc-<your-student-id>` (must be unique in your account)
   - **Platform:** `.NET Core on Linux`
   - **Platform branch:** `.NET 8 running on 64bit Amazon Linux 2023`
   - **Application code:** Select **Upload your code**
     - **Version label:** `v1`
     - **Local file:** Upload **`servicecalc-eb.zip`**
   - **Presets:** Select **Single instance (free tier eligible)**
   - Click **Next**.
4. **Step 2 — Configure service access:**
   - **Service role:** Select **Use an existing service role** (e.g., `aws-elasticbeanstalk-service-role`) if one exists, or choose **Create and use new service role**.
   - **EC2 instance profile:** Select `aws-elasticbeanstalk-ec2-role` (if missing, create a role in IAM with `AWSElasticBeanstalkWebTier` permission and attach it here).
   - Click **Next**.
5. **Step 3 — Networking / Traffic / Monitoring (optional):**
   - You can leave the defaults and click **Skip to review** (or click **Next** through Steps 3–5).
6. **Review & Submit:**
   - Click **Submit** and wait **3–5 minutes** until the Environment Health turns **Ok** (green).
7. Click the **Domain** link shown at the top of the environment page (e.g., `http://wcf-calc-xxxx.<region>.elasticbeanstalk.com`).

---

## 🌐 Task 5: Test the Live AWS Deployment (10 Mins)

Copy your Elastic Beanstalk URL (for example, `http://wcf-calc-12345.us-east-1.elasticbeanstalk.com`) — **use `http://`**, not `https://`.

1. **Browser Health Check & WSDL:**
   - Open `http://<your-eb-domain>/` → confirms `default.html` loads from AWS.
   - Open `http://<your-eb-domain>/Service1.svc?wsdl` → confirms WSDL is live on AWS.
2. **Postman Test:**
   - In Postman, click your collection **CCD Week 4 - WCF Calculator (SOAP)** → **Variables** tab.
   - Change `baseUrl` Current Value from `http://localhost:5000` to `http://<your-eb-domain>` and click **Save**.
   - Run **3. SOAP - Add (12 + 8)** and **6. SOAP - Divide (12 / 4)** against AWS!
3. **C# Client Test:**
   - In your terminal, run:
     ```bash
     dotnet run --project ClientCalc
     ```
   - Paste **`http://<your-eb-domain>/Service1.svc`** when asked for the service URL, enter two numbers, and verify all 4 operations return results from AWS!

---

## 🧹 Task 6: Clean Up AWS Resources (Important!)

To avoid consuming Free Tier hours or incurring charges after you finish the lab:
1. In the **AWS Elastic Beanstalk Console**, open your environment → **Actions → Terminate environment**.
2. Wait for termination to complete, then delete the application under **Applications**.

*(No GitHub push is required for this lab—keep your screenshots of the live AWS WSDL, Postman response, and `ClientCalc` output for your lab notes / report evidence.)*
