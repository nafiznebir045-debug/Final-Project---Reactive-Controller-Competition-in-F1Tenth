#!/usr/bin/env python3
"""
F1TENTH Live Telemetry Floating HUD Window
Exact match for:
F1TENTH SAKHIR TELEMETRY (Sepang edition)
DRIVER: NEBIR NAFIZ MOLLAH(20251576) | GROUP 3
"""

import sys
import json
import urllib.request
import tkinter as tk
from tkinter import ttk


class TelemetryHUD(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("F1Tenth Live Telemetry - Sepang")
        self.geometry("490x700")
        self.minsize(470, 640)
        self.configure(bg="#151515")

        # Keep on top so it floats nicely over RViz
        self.attributes("-topmost", True)

        self.setup_ui()
        self.poll_telemetry()

    def setup_ui(self):
        # Top Header Box
        header_frame = tk.Frame(self, bg="#1a1a1a", bd=1, relief="solid", highlightbackground="#d49b16", highlightthickness=1.5)
        header_frame.pack(fill="x", padx=10, pady=(10, 8))

        # Title & Driver
        top_sub = tk.Frame(header_frame, bg="#1a1a1a")
        top_sub.pack(fill="x", padx=12, pady=10)

        left_title = tk.Frame(top_sub, bg="#1a1a1a")
        left_title.pack(side="left", fill="both", expand=True)

        self.lbl_title = tk.Label(
            left_title,
            text="F1TENTH SEPANG TELEMETRY",
            font=("DejaVu Sans", 14, "bold"),
            fg="#ffffff",
            bg="#1a1a1a",
            anchor="w"
        )
        self.lbl_title.pack(fill="x")

        self.lbl_driver = tk.Label(
            left_title,
            text="DRIVER: NEBIR NAFIZ MOLLAH(20251576)  |  GROUP 3",
            font=("DejaVu Sans Mono", 8, "bold"),
            fg="#e09d18",
            bg="#1a1a1a",
            anchor="w"
        )
        self.lbl_driver.pack(fill="x", pady=(2, 0))

        # Status badge (RACING / FINISHED)
        self.status_box = tk.Label(
            top_sub,
            text="RACING",
            font=("DejaVu Sans", 10, "bold"),
            fg="#d49b16",
            bg="#1a1a1a",
            bd=1,
            relief="solid",
            highlightbackground="#d49b16",
            highlightthickness=1,
            padx=12,
            pady=4
        )
        self.status_box.pack(side="right")

        # Middle Metric Cards (Lap Progress, Status/Timer, Fastest Lap)
        cards_frame = tk.Frame(self, bg="#151515")
        cards_frame.pack(fill="x", padx=10, pady=4)
        cards_frame.columnconfigure(0, weight=1)
        cards_frame.columnconfigure(1, weight=1)
        cards_frame.columnconfigure(2, weight=1)

        # Card 1: Lap Progress
        card1 = tk.Frame(cards_frame, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#333333", highlightthickness=1)
        card1.grid(row=0, column=0, sticky="nsew", padx=(0, 4), ipady=6)

        tk.Label(card1, text="LAP PROGRESS", font=("DejaVu Sans", 7, "bold"), fg="#888888", bg="#1e1e1e").pack(anchor="w", padx=8, pady=(4, 0))
        self.lbl_lap = tk.Label(card1, text="1 / 10", font=("DejaVu Sans", 18, "bold"), fg="#40ea30", bg="#1e1e1e")
        self.lbl_lap.pack(anchor="w", padx=8)
        self.lbl_completed = tk.Label(card1, text="Completed: 0", font=("DejaVu Sans", 7), fg="#888888", bg="#1e1e1e")
        self.lbl_completed.pack(anchor="w", padx=8, pady=(0, 4))

        # Card 2: Status / Timer
        card2 = tk.Frame(cards_frame, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#333333", highlightthickness=1)
        card2.grid(row=0, column=1, sticky="nsew", padx=2, ipady=6)

        tk.Label(card2, text="STATUS / TIMER", font=("DejaVu Sans", 7, "bold"), fg="#888888", bg="#1e1e1e").pack(anchor="w", padx=8, pady=(4, 0))
        self.lbl_timer = tk.Label(card2, text="00:00.00", font=("DejaVu Sans Mono", 14, "bold"), fg="#ffffff", bg="#1e1e1e")
        self.lbl_timer.pack(anchor="w", padx=8, pady=(2, 0))
        self.lbl_total_time = tk.Label(card2, text="Total Run: 0.0s", font=("DejaVu Sans", 7), fg="#888888", bg="#1e1e1e")
        self.lbl_total_time.pack(anchor="w", padx=8, pady=(0, 4))

        # Card 3: Fastest Lap
        card3 = tk.Frame(cards_frame, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#d49b16", highlightthickness=1)
        card3.grid(row=0, column=2, sticky="nsew", padx=(4, 0), ipady=6)

        tk.Label(card3, text="FASTEST LAP", font=("DejaVu Sans", 7, "bold"), fg="#e09d18", bg="#1e1e1e").pack(anchor="w", padx=8, pady=(4, 0))
        self.lbl_best = tk.Label(card3, text="--:--.--", font=("DejaVu Sans Mono", 14, "bold"), fg="#f0b624", bg="#1e1e1e")
        self.lbl_best.pack(anchor="w", padx=8, pady=(2, 0))
        self.lbl_record = tk.Label(card3, text="Record: --", font=("DejaVu Sans", 7), fg="#888888", bg="#1e1e1e")
        self.lbl_record.pack(anchor="w", padx=8, pady=(0, 4))

        # Speed & Steer Gauges Frame
        gauges_frame = tk.Frame(self, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#333333", highlightthickness=1)
        gauges_frame.pack(fill="x", padx=10, pady=6, ipady=4)
        gauges_frame.columnconfigure(0, weight=1)
        gauges_frame.columnconfigure(1, weight=1)

        # Speed Column
        spd_col = tk.Frame(gauges_frame, bg="#1e1e1e")
        spd_col.grid(row=0, column=0, sticky="nsew", padx=10, pady=6)
        self.lbl_speed_val = tk.Label(spd_col, text="SPEED: 0.00 m/s (0.0 km/h)", font=("DejaVu Sans Mono", 8, "bold"), fg="#ffffff", bg="#1e1e1e")
        self.lbl_speed_val.pack(anchor="w")

        self.spd_canvas = tk.Canvas(spd_col, height=12, bg="#2a2a2a", highlightthickness=0)
        self.spd_canvas.pack(fill="x", pady=4)
        self.spd_bar = self.spd_canvas.create_rectangle(0, 0, 0, 12, fill="#40ea30", width=0)

        # Steer Column
        steer_col = tk.Frame(gauges_frame, bg="#1e1e1e")
        steer_col.grid(row=0, column=1, sticky="nsew", padx=10, pady=6)
        self.lbl_steer_val = tk.Label(steer_col, text="STEER: 0.0 deg", font=("DejaVu Sans Mono", 8, "bold"), fg="#ffffff", bg="#1e1e1e")
        self.lbl_steer_val.pack(anchor="w")

        self.steer_canvas = tk.Canvas(steer_col, height=12, bg="#2a2a2a", highlightthickness=0)
        self.steer_canvas.pack(fill="x", pady=4)
        self.steer_cursor = self.steer_canvas.create_rectangle(0, 0, 0, 12, fill="#38bdf8", width=0)

        # Lap Split History Section
        history_header = tk.Frame(self, bg="#151515")
        history_header.pack(fill="x", padx=12, pady=(6, 2))
        self.lbl_history_title = tk.Label(
            history_header,
            text="LAP SPLIT HISTORY (0 LAPS RECORDED)",
            font=("DejaVu Sans", 8, "bold"),
            fg="#888888",
            bg="#151515"
        )
        self.lbl_history_title.pack(anchor="w")

        # Table container with yellow sidebar accent
        table_container = tk.Frame(self, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#333333", highlightthickness=1)
        table_container.pack(fill="both", expand=True, padx=10, pady=2)

        accent_bar = tk.Frame(table_container, bg="#e09d18", width=4)
        accent_bar.pack(side="right", fill="y", pady=2)

        # Table Header
        tbl_hdr = tk.Frame(table_container, bg="#1e1e1e")
        tbl_hdr.pack(fill="x", padx=8, pady=(6, 2))

        tk.Label(tbl_hdr, text="Lap", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=8, anchor="w").pack(side="left")
        tk.Label(tbl_hdr, text="Split Time", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=12, anchor="w").pack(side="left")
        tk.Label(tbl_hdr, text="Diff vs Best", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=14, anchor="w").pack(side="left")
        tk.Label(tbl_hdr, text="Status", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", anchor="w").pack(side="left", fill="x", expand=True)

        self.rows_frame = tk.Frame(table_container, bg="#1e1e1e")
        self.rows_frame.pack(fill="both", expand=True, padx=8, pady=2)

        # Overtake History Section
        self.lbl_overtake_title = tk.Label(
            self,
            text="OVERTAKE HISTORY (0 OVERTAKES)",
            font=("DejaVu Sans", 8, "bold"),
            fg="#00d4ff",
            bg="#151515",
            anchor="w"
        )
        self.lbl_overtake_title.pack(fill="x", padx=12, pady=(6, 2))

        ot_container = tk.Frame(self, bg="#1e1e1e", bd=1, relief="solid", highlightbackground="#00d4ff", highlightthickness=1)
        ot_container.pack(fill="x", padx=10, pady=2)

        ot_hdr = tk.Frame(ot_container, bg="#1e1e1e")
        ot_hdr.pack(fill="x", padx=8, pady=(4, 2))
        tk.Label(ot_hdr, text="Target", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=10, anchor="w").pack(side="left")
        tk.Label(ot_hdr, text="Lap", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=8, anchor="w").pack(side="left")
        tk.Label(ot_hdr, text="Lap Time", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", width=12, anchor="w").pack(side="left")
        tk.Label(ot_hdr, text="Pass Speed", font=("DejaVu Sans", 8, "bold"), fg="#777777", bg="#1e1e1e", anchor="w").pack(side="left", fill="x", expand=True)

        self.overtake_rows_frame = tk.Frame(ot_container, bg="#1e1e1e")
        self.overtake_rows_frame.pack(fill="x", padx=8, pady=(0, 4))

        # Bottom Summary Bar
        bottom_bar = tk.Frame(self, bg="#151515")
        bottom_bar.pack(fill="x", padx=12, pady=6)
        self.lbl_summary = tk.Label(
            bottom_bar,
            text="0 LAPS RECORDED  |  AVG: 0.00s  |  FASTEST: --  |  0 COLLISIONS",
            font=("DejaVu Sans Mono", 8, "bold"),
            fg="#40ea30",
            bg="#151515"
        )
        self.lbl_summary.pack(anchor="w")

        # Footer Credit
        footer_bar = tk.Frame(self, bg="#151515")
        footer_bar.pack(fill="x", padx=12, pady=(0, 6))
        tk.Label(
            footer_bar,
            text="Track: Sepang  |  Algorithm: FTG + Disparity Extender",
            font=("DejaVu Sans", 7),
            fg="#555555",
            bg="#151515"
        ).pack(side="left")
        tk.Label(
            footer_bar,
            text="Vehicle Sensors",
            font=("DejaVu Sans", 7, "bold"),
            fg="#e09d18",
            bg="#151515"
        ).pack(side="right")

    def poll_telemetry(self):
        try:
            req = urllib.request.Request("http://127.0.0.1:8088/telemetry", headers={"User-Agent": "HUD"})
            with urllib.request.urlopen(req, timeout=0.15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                self.update_data(data)
        except Exception:
            pass
        self.after(100, self.poll_telemetry)

    def update_data(self, data):
        lap = data.get("lap", 1)
        target_laps = data.get("target_laps", 10)
        curr_time = data.get("lap_time", 0.0)
        best_time = data.get("best_lap_time", None)
        speed = data.get("speed", 0.0)
        speed_kmh = data.get("speed_kmh", speed * 3.6)
        steer_deg = data.get("steer_deg", 0.0)
        collisions = data.get("collisions", 0)
        history = data.get("history", [])
        is_finished = data.get("race_finished", False)

        # Lap Progress
        completed = len(history)
        self.lbl_lap.config(text=f"{lap} / {target_laps}")
        self.lbl_completed.config(text=f"Completed: {completed}")

        # Current lap timer formatted mm:ss.cc
        mins = int(curr_time // 60)
        secs = curr_time % 60
        timer_str = f"{mins:02d}:{secs:05.2f}"
        self.lbl_timer.config(text=timer_str)

        total_sim_time = sum(h.get("time", 0.0) for h in history) + curr_time
        self.lbl_total_time.config(text=f"Total Run Time: {total_sim_time:.1f}s")

        # Fastest Lap Card
        if best_time is not None:
            b_mins = int(best_time // 60)
            b_secs = best_time % 60
            self.lbl_best.config(text=f"{b_mins:02d}:{b_secs:05.2f}")
            self.lbl_record.config(text=f"Record: {best_time:.2f}s")
        else:
            self.lbl_best.config(text="--:--.--")
            self.lbl_record.config(text="Record: --")

        # Status badge
        if is_finished:
            self.status_box.config(text="FINISHED", fg="#40ea30", highlightbackground="#40ea30")
        else:
            self.status_box.config(text="RACING", fg="#d49b16", highlightbackground="#d49b16")

        # Speed Gauge
        self.lbl_speed_val.config(text=f"SPEED: {speed:.2f} m/s ({speed_kmh:.1f} km/h)")
        spd_w = self.spd_canvas.winfo_width()
        if spd_w > 1:
            ratio = min(1.0, max(0.0, speed / 18.0))
            self.spd_canvas.coords(self.spd_bar, 0, 0, spd_w * ratio, 12)

        # Steer Gauge
        sign = "+" if steer_deg > 0.05 else ("-" if steer_deg < -0.05 else " ")
        self.lbl_steer_val.config(text=f"STEER: {sign}{abs(steer_deg):.1f} deg")
        steer_w = self.steer_canvas.winfo_width()
        if steer_w > 1:
            mid = steer_w / 2.0
            steer_ratio = max(-1.0, min(1.0, steer_deg / 24.0))
            cur_pos = mid + (steer_ratio * (mid - 10))
            self.steer_canvas.coords(self.steer_cursor, cur_pos - 6, 0, cur_pos + 6, 12)

        # History Table Rows
        self.lbl_history_title.config(text=f"LAP SPLIT HISTORY ({len(history)} LAPS RECORDED)")
        for widget in self.rows_frame.winfo_children():
            widget.destroy()

        for idx, h in enumerate(history):
            l_num = h.get("lap", idx + 1)
            t_val = h.get("time", 0.0)
            is_best = h.get("is_best", False)
            col_count = h.get("collisions", 0)

            diff_str = ""
            if is_best:
                diff_str = "BEST LAP"
                status_str = f"CLEAN - RECORD"
                row_fg = "#f0b624"
            else:
                if best_time:
                    diff_val = t_val - best_time
                    diff_str = f"+{diff_val:.2f}s"
                status_str = f"CLEAN ({col_count} COL)"
                row_fg = "#ffffff"

            row = tk.Frame(self.rows_frame, bg="#1e1e1e")
            row.pack(fill="x", pady=1)

            tk.Label(row, text=f"Lap {l_num:02d}", font=("DejaVu Sans", 8, "bold" if is_best else "normal"), fg=row_fg, bg="#1e1e1e", width=8, anchor="w").pack(side="left")
            tk.Label(row, text=f"{t_val:.2f} s", font=("DejaVu Sans Mono", 8), fg=row_fg, bg="#1e1e1e", width=12, anchor="w").pack(side="left")
            tk.Label(row, text=diff_str, font=("DejaVu Sans", 8, "bold" if is_best else "normal"), fg="#e09d18" if is_best else "#888888", bg="#1e1e1e", width=14, anchor="w").pack(side="left")
            tk.Label(row, text=status_str, font=("DejaVu Sans", 8, "bold" if is_best else "normal"), fg="#f0b624" if is_best else "#40ea30", bg="#1e1e1e", anchor="w").pack(side="left", fill="x", expand=True)

        # Overtake History Rows
        overtakes = data.get("overtakes", [])
        self.lbl_overtake_title.config(text=f"OVERTAKE HISTORY ({len(overtakes)} OVERTAKES)")
        for widget in self.overtake_rows_frame.winfo_children():
            widget.destroy()

        if not overtakes:
            tk.Label(
                self.overtake_rows_frame,
                text="Waiting for overtake...",
                font=("DejaVu Sans", 8, "italic"),
                fg="#666666",
                bg="#1e1e1e",
                anchor="w"
            ).pack(fill="x", pady=2)
        else:
            for ot in overtakes[-6:]:
                row = tk.Frame(self.overtake_rows_frame, bg="#1e1e1e")
                row.pack(fill="x", pady=1)
                tk.Label(row, text=f"{ot.get('car', 'OPP')}", font=("DejaVu Sans", 8, "bold"), fg="#00d4ff", bg="#1e1e1e", width=10, anchor="w").pack(side="left")
                tk.Label(row, text=f"Lap {ot.get('lap', 1):02d}", font=("DejaVu Sans", 8), fg="#ffffff", bg="#1e1e1e", width=8, anchor="w").pack(side="left")
                tk.Label(row, text=f"{ot.get('lap_time', 0.0):.2f} s", font=("DejaVu Sans Mono", 8), fg="#ffffff", bg="#1e1e1e", width=12, anchor="w").pack(side="left")
                tk.Label(row, text=f"{ot.get('speed', 0.0):.2f} m/s  PASSED", font=("DejaVu Sans", 8, "bold"), fg="#40ea30", bg="#1e1e1e", anchor="w").pack(side="left", fill="x", expand=True)

        # Summary Bar
        if history:
            avg_t = sum(h.get("time", 0.0) for h in history) / len(history)
            best_t_str = f"{best_time:.2f}s" if best_time else "--"
            self.lbl_summary.config(
                text=f"{len(history)} LAPS | AVG: {avg_t:.2f}s | BEST: {best_t_str} | OVERTAKES: {len(overtakes)} | {collisions} COL"
            )
        else:
            self.lbl_summary.config(
                text=f"0 LAPS | AVG: 0.00s | BEST: -- | OVERTAKES: {len(overtakes)} | {collisions} COL"
            )


if __name__ == '__main__':
    app = TelemetryHUD()
    app.mainloop()
