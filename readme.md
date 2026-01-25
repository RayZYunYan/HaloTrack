# 🛡️ HaloTrack: Zero-Wearable OR Hand Hygiene Monitor

**HaloTrack** is a computer-vision-based monitoring system designed for Operating Rooms (OR). It ensures medical staff adhere to "Gold Standard" hand hygiene protocols without requiring any wearable sensors or manual logging.

---

## 🚀 Key Features
* **Dynamic Identity Binding**: Link physical cap patterns (markers) to specific staff members for each shift.
* **Sequential Workflow Tracking**: Monitors movement steps from the Antechamber to the OR.
* **AI Hand Hygiene Verification**: Uses pose estimation to verify scrubbing duration ($>180s$) and technique compliance.
* **Smart Access Control**: Automatically flags "Protocol Breaches" and simulates access denial for non-compliant entries.
* **Impact Analytics**: Real-time dashboard showing compliance rates by role and risk alerts prevented.

---

## 💻 Tech Stack
* **Frontend**: Streamlit (Python-based web framework).
* **Data Handling**: Pandas.
* **Visualization**: Altair (for high-fidelity, horizontal-labeled charts).

---

## 🛠️ Installation & Setup

### 1. Environment Setup
It is recommended to use a virtual environment to avoid dependency conflicts.

```powershell
# Create a virtual environment
python -m venv halotrack_env

# Activate the environment
.\halotrack_env\Scripts\activate
```

### 2. Install Dependencies
Ensure you are in the activated environment and run:
```powershell
pip install -r requirements.txt
```

### 3. Run the Application
```powershell
python main.py
```

## License & Copyright

Copyright © 2026 Rui Zhang, Yuxuan Qian, Yunfei Wang, Kaicheng Li. All rights reserved.

**Proprietary Notice:**
This project contains proprietary source code and business intellectual property. 

- **No Commercial Use:** This software and its associated ideas may not be used for any commercial purpose without prior written consent from the owner.
- **Intellectual Property:** All rights to the underlying business logic and innovative concepts are strictly reserved.

For any inquiries regarding commercial licenses or permissions, please feel free to reach out via rayzhang418@gmail.com.