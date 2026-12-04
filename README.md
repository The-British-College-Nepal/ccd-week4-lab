# ☁️ CCD Week 4 Lab — Cross-Platform WCF (.NET 8) on AWS Elastic Beanstalk

**Module:** Cloud Computing Development (Level 6 · CRN 17561)  
**Institution:** Leeds Beckett University · Delivered at The British College Nepal  
**Works on:** macOS (Apple Silicon & Intel) · Windows · Linux

---

## 📄 Lab Materials
* **Step-by-Step Guide (Markdown):** [WEEK_4_LAB_GUIDE.md](WEEK_4_LAB_GUIDE.md)
* **Printable / Offline Handout (PDF):** [CCD_Week4_PaaS_DotNet_EB_Lab_Guide.pdf](CCD_Week4_PaaS_DotNet_EB_Lab_Guide.pdf)
* **Starter Code Download (ZIP):** [WcfCalc-Starter.zip](WcfCalc-Starter.zip)

---

## 📁 Repository Contents
```text
├── WEEK_4_LAB_GUIDE.md                     ← Full lab instructions
├── CCD_Week4_PaaS_DotNet_EB_Lab_Guide.pdf  ← PDF lab handout
├── WcfCalc-Starter.zip                     ← Clean starter archive for students
├── WcfCalc.sln                             ← .NET 8 solution
├── ServiceCalc/                            ← CoreWCF SOAP web service + health-check page
├── ClientCalc/                             ← .NET 8 console WCF client
└── postman/                                ← Postman SOAP collection
```

---

## 🚀 Quick Run
```bash
# Terminal 1 — Start the WCF Web Service (http://localhost:5000)
dotnet run --project ServiceCalc

# Terminal 2 — Run the C# Console Client
dotnet run --project ClientCalc
```
Open `http://localhost:5000/` for the health-check page and `http://localhost:5000/Service1.svc?wsdl` for the WSDL contract.
