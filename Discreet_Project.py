import tkinter as tk
from tkinter import ttk
from tkinter.font import BOLD

class SmartHomeLogicPro:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Home Security & Logic Engine - Professional Edition")
        self.root.geometry("1100x850")
        self.root.configure(bg="#f0f2f5") # Light Grayish Background

        # Team Members: Ifza Khalid, Javeria Siddiqui, Hala Siddiqui
        self.p_var = tk.BooleanVar(value=False)
        self.q_var = tk.BooleanVar(value=False)

        # --- DATA STRUCTURE ---
        self.scenario_data = {
            "1. Intruder Alert": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Security System Armed?", "Is Movement Detected?"),
                "states": {
                    (False, False): "System Disarmed: You are home and moving freely. Alarm is OFF.",
                    (True, False): "System Armed: Security is active and monitoring. No movement detected.",
                    (False, True): "Bypass Mode: Movement detected while system is OFF (Normal activity).",
                    (True, True): "INTRUSION DETECTED: System is armed and unauthorized movement found! ALARM ON!"
                }
            },
            "2. Fire Alarm System": {
                "logic": lambda p, q: p or q,
                "expr": "P ∨ Q",
                "labels": ("Is Smoke Detected?", "Is High Heat Detected?"),
                "states": {
                    (False, False): "System Safe: No smoke or extreme heat detected. Environment is normal.",
                    (True, False): "ALARM ACTIVE: Smoke detected! Potential fire hazard in the building.",
                    (False, True): "ALARM ACTIVE: Unusual heat levels detected! Checking for fire source.",
                    (True, True): "CRITICAL ALERT: Both smoke and heat detected! Evacuate immediately!"
                }
            },
            "3. Smart Garden Sprinkler": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Soil Dry?", "Is it Watering Time?"),
                "states": {
                    (False, False): "System Idle: Soil is already moist and it is not the scheduled time.",
                    (True, False): "Standby: Soil is dry, but waiting for the scheduled time (morning/evening).",
                    (False, True): "Water Saving: It is the scheduled time, but the soil is already wet. No water needed.",
                    (True, True): "Sprinklers Active: Soil is dry and it is the correct time. Watering the garden now."
                }
            },
            "4. Smart Window Blinds": {
                "logic": lambda p, q: p or q,
                "expr": "P ∨ Q",
                "labels": ("Is it Very Bright Outside?", "Is Privacy Mode ON?"),
                "states": {
                    (False, False): "Open: Outside light is pleasant and privacy mode is off. Blinds are UP.",
                    (True, False): "Sun Protection: It's too bright outside. Blinds are DOWN to keep the room cool.",
                    (False, True): "Privacy Mode: User requested privacy. Blinds are DOWN.",
                    (True, True): "Full Coverage: It's bright and privacy is requested. Blinds are securely CLOSED."
                }
            },
            "5. Smart Door Access": {
                "logic": lambda p, q: p or q,
                "expr": "P ∨ Q",
                "labels": ("Is Fingerprint Valid?", "Is PIN Code Correct?"),
                "states": {
                    (False, False): "Access Denied: Neither fingerprint nor PIN code was recognized. Door remains LOCKED.",
                    (True, False): "Access Granted: Fingerprint recognized. Welcome home!",
                    (False, True): "Access Granted: PIN code verified. Door is now UNLOCKED.",
                    (True, True): "Access Granted: Dual verification successful. Entry permitted."
                }
            },
            "6. Smart ECO AC/Fan": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Someone in the Room?", "High Heat & Humidity?"),
                "states": {
                    (False, False): "System Idle: Room is empty and weather is pleasant. All cooling is OFF.",
                    (True, False): "Economy Mode: Someone is present but weather is mild. Only the FAN is running.",
                    (False, True): "Energy Saver: Heat is high but room is empty. System remains OFF to save power.",
                    (True, True): "Maximum Cooling: Room is occupied with high heat/humidity. AC is now ON!"
                }
            },
            "7. Smart Eco-Lighting": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is it Dark?", "Is Someone Present?"),
                "states": {
                    (False, False): "Power Saving: Room is bright and empty. Light is OFF.",
                    (True, False): "Power Saving: It is dark, but the room is empty. Light is OFF.",
                    (False, True): "Power Saving: Room is occupied, but daylight is sufficient. Light is OFF.",
                    (True, True): "Light Active: Room is dark and occupied. Light is now ON."
                }
            },
            "8. Smart Water Heater": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Tank Full?", "Is Water Cold?"),
                "states": {
                    (False, False): "System Off: Tank is empty and water is already warm. No heating needed.",
                    (True, False): "Standby Mode: Tank is full, but the water is already at the right temperature.",
                    (False, True): "SAFETY ALERT: Water is cold but the tank is EMPTY! Heater remains OFF to prevent damage.",
                    (True, True): "Heater Active: Tank is full and water is cold. Starting the heating process now."
                }
            },
            "9. Garage Door": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Access Key Valid?", "Is Safety Sensor Clear?"),
                "states": {
                    (False, False): "System Locked: No valid key detected and the pathway is blocked.",
                    (True, False): "Safety Warning: Key is valid, but something is blocking the door! Door will not move.",
                    (False, True): "Waiting: Pathway is clear, but a valid access key is required to open the door.",
                    (True, True): "Access Granted: Key verified and pathway is clear. The door is now opening."
                }
            },
            "10. Emergency Light": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is Main Power Out?", "Is it Dark in the Room?"),
                "states": {
                    (False, False): "System Idle: Main power is ON and room is bright. Emergency light is OFF.",
                    (True, False): "Power Outage: Main power is gone, but the room has daylight. Saving battery.",
                    (False, True): "Normal Night: Main power is ON. You probably turned off the lights to sleep.",
                    (True, True): "EMERGENCY: Power is out AND it's dark. Emergency light is now ON!",
                }
            },
            "11. Smart Rain Roof": {
                "logic": lambda p, q: p and q,
                "expr": "P ∧ Q",
                "labels": ("Is it Raining?", "Is Auto-Close Mode ON?"),
                "states": {
                    (False, False): "Sky Clear: No rain and auto-mode is off. Roof remains OPEN.",
                    (True, False): "Enjoy the Rain: It is raining, but Auto-Close is OFF. Roof stays OPEN.",
                    (False, True): "Standby: Auto-Close is ON, but there is no rain. Roof remains OPEN.",
                    (True, True): "Protection Active: Rain detected and Auto-Close is ON. Closing the roof now!"
                }
            },
            "12. Hybrid Solar System": {
                "logic": lambda p, q: p or q,
                "expr": "P ∨ Q",
                "labels": ("Is Sunlight Available?", "Is Main Grid Power ON?"),
                "states": {
                    (False, False): "Critical: No sunlight and no grid power. Battery cannot charge!",
                    (True, False): "Solar Mode: Charging via Sunlight. Saving grid electricity.",
                    (False, True): "Night Mode: No sun, but charging via Main Grid to keep battery ready.",
                    (True, True): "Hybrid Mode: Both sources available. Using Solar as priority for charging."
                }
            }

            # we can add more scenerios....
        }
        self.setup_ui()

    def setup_ui(self):
        # --- SIDEBAR (Light Professional) ---
        sidebar = tk.Frame(self.root, bg="#350303", width=300, highlightthickness=1, highlightbackground="#F3F4F4")
        sidebar.pack_propagate(False)
        sidebar.pack(side="left", fill="y")

        line = tk.Frame(self.root, bg="#350303", width=2)
        line.pack(side="left", fill="y")

        tk.Label(sidebar, text="SENTIENT\nHOME", font=("Segoe UI Black", 30), 
                 fg="#F3F4F4", bg="#350303").pack(pady=40)

        tk.Label(sidebar, text="SYSTEM ACTIVE!", font=("Segoe UI Black", 12, "bold"), 
                 fg="#1e8e3e", bg="#350303").pack(pady=(0, 20))

        # Team Section with Names
        tk.Label(sidebar, text="JAVERIA SIDDIQUI\nHALA SIDDIQUI \nIFZA KHALID", 
                 font=("Segoe UI Semibold", 12, "bold"), fg="#F3F4F4", bg="#350303").pack(side="bottom", pady=(0, 20))

        tk.Label(sidebar, text="TEAM MEMBERS:", font=("Segoe UI Semibold", 12, "bold"), 
                 fg="#F3F4F4", bg="#350303").pack(side="bottom", pady=(0, 5))

        # Main Area (Clean Light Mode)
        content = tk.Frame(self.root, bg="#f0f2f5", padx=50, pady=40)
        content.pack(side="right", fill="both", expand=True)

        tk.Label(content, text="AUTONOMOUS LOGIC FRAMEWORK", font=("Trebuchet MS", 30, "bold"), bg="#f0f2f5", fg="#202124").pack(anchor="w")

        # Dropdown
        tk.Label(content, text="CHOOSE AUTOMATION SCENARIO", font=("Segoe UI Semibold", 12, "bold"), bg="#f0f2f5", fg="#5f6368").pack(anchor="w", pady=(30, 5))
        
        self.scenario_drop = ttk.Combobox(content, values=list(self.scenario_data.keys()), font=("Segoe UI Semibold", 12), state="readonly")
        self.scenario_drop.pack(fill="x", pady=10)
        self.scenario_drop.set("Select a Scenario")
        self.scenario_drop.bind("<<ComboboxSelected>>", self.update_display)

        # Control Buttons (Modern Light Look)
        btn_frame = tk.Frame(content, bg="#f0f2f5")
        btn_frame.pack(fill="x", pady=20)

        self.p_btn = tk.Button(btn_frame, text="SENSOR P: OFF", font=("Segoe UI Semibold", 10, "bold"), bg="#ffffff", fg="#202124", padx=30, pady=15, bd=0, highlightthickness=1, highlightbackground="#00d4ff", command=lambda: self.toggle('P'))
        self.p_btn.pack(side="left", padx=(0, 15))

        self.q_btn = tk.Button(btn_frame, text="SENSOR Q: OFF", font=("Segoe UI Semibold", 10, "bold"), bg="#ffffff", fg="#202124", padx=30, pady=15, bd=0, highlightthickness=1, highlightbackground="#00d4ff", command=lambda: self.toggle('Q'))
        self.q_btn.pack(side="left")

        # --- LIGHT NEON INFO BOX ---
        self.info_box = tk.LabelFrame(content, text=" Live Status... ", font=("Segoe UI Semibold", 12, "bold"), bg="#ffffff", padx=20, pady=25, fg="#350303", highlightthickness=1, highlightbackground="#350303", bd=0)
        self.info_box.pack(fill="x", pady=20)

        self.desc_text = tk.Label(self.info_box, text="Kindly select a scenario to start the analysis.", font=("Segoe UI Semibold", 12), bg="#ffffff", fg="#3c4043", wraplength=600, justify="left")
        self.desc_text.pack(fill="x")

        # Results Label
        self.res_label = tk.Label(content, text="RESULT:---", font=("Segoe UI Semibold", 23, "bold"), bg="#f0f2f5", fg="#dadce0")
        self.res_label.pack(pady=10)

        # Truth Table (Dark contrast for readability)
        tk.Label(content, text="MATHEMATICAL TRUTH TABLE", font=("Segoe UI Semibold", 12, "bold"), bg="#f0f2f5", fg="#5f6368").pack(anchor="w")
        self.table_text = tk.Text(content, height=7, font=("Consolas", 11), bg="#202124", fg="#00d4ff", padx=20, pady=20, bd=0, highlightthickness=1, highlightbackground="#00d4ff")
        self.table_text.pack(fill="x", pady=10)

    def toggle(self, sensor):
        if sensor == 'P': self.p_var.set(not self.p_var.get())
        else: self.q_var.set(not self.q_var.get())
        self.update_display()

    def update_display(self, event=None):
        name = self.scenario_drop.get()
        if name not in self.scenario_data: return

        data = self.scenario_data[name]
        p, q = self.p_var.get(), self.q_var.get()
        result = data["logic"](p, q)

        label_p, label_q = data["labels"]
        # Update buttons for Light Mode
        self.p_btn.config(text=f"{label_p}: {'ON' if p else 'OFF'}", bg="#e8f0fe" if p else "#ffffff", fg="#1a73e8" if p else "#202124")
        self.q_btn.config(text=f"{label_q}: {'ON' if q else 'OFF'}", bg="#e8f0fe" if q else "#ffffff", fg="#1a73e8" if q else "#202124")

        current_explanation = data["states"][(p, q)]
        self.desc_text.config(text=current_explanation)

        res_text = "● SYSTEM ACTIVE / TRUE" if result else "○ SYSTEM INACTIVE / FALSE"
        res_color = "#1e8e3e" if result else "#d93025"
        self.res_label.config(text=res_text, fg=res_color)

        self.draw_table(name, p, q)

    def draw_table(self, name, curr_p, curr_q):
        header = f"{'P':<10} | {'Q':<10} | {'OUTPUT':<10}\n" + "-"*40 + "\n"
        content = ""
        for p in [True, False]:
            for q in [True, False]:
                res = self.scenario_data[name]["logic"](p, q)
                row = f"{str(p):<10} | {str(q):<10} | {str(res):<10}"
                if p == curr_p and q == curr_q: row += "  ★ (CURRENT)"
                content += row + "\n"
        
        self.table_text.config(state="normal")
        self.table_text.delete("1.0", tk.END)
        self.table_text.insert(tk.END, header + content)
        self.table_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartHomeLogicPro(root)
    root.mainloop()
