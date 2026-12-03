import tkinter as tk
from tkinter import messagebox
import random

W, H = 1080, 620
BINS = {"NORTH": 150, "SOUTH": 240, "EAST": 330, "WEST": 420, "REJECT": 510}
COLORS = {"NORTH":"#3b82f6","SOUTH":"#22c55e","EAST":"#f59e0b","WEST":"#a78bfa","UNKNOWN":"#ef4444"}

class Warehouse:
    def __init__(self, root):
        self.root=root; root.title("SWYNEX | Smart Warehouse Sorting Robot")
        root.geometry("1120x850"); root.configure(bg="#0f172a")
        self.running=False; self.emergency=False; self.after_id=None
        self.items=[]; self.serial=101
        self.counts={k:0 for k in BINS}
        head=tk.Frame(root,bg="#111c33",padx=16,pady=12); head.pack(fill="x")
        tk.Label(head,text="SWYNEX | SMART WAREHOUSE ROBOT",bg="#111c33",fg="white",font=("Arial",18,"bold")).pack(anchor="w")
        tk.Label(head,text="Animated Python working model • Scanner • Conveyor • Auto diverter • Safety controls",bg="#111c33",fg="#94a3b8").pack(anchor="w")
        bar=tk.Frame(root,bg="#0f172a",pady=9); bar.pack(fill="x")
        self.button(bar,"▶ START","#16a34a",self.start).pack(side="left",padx=4)
        self.button(bar,"＋ ADD PACKAGE","#2563eb",self.add).pack(side="left",padx=4)
        self.button(bar,"Ⅱ PAUSE","#475569",self.pause).pack(side="left",padx=4)
        self.button(bar,"↻ RESET","#475569",self.reset).pack(side="left",padx=4)
        self.button(bar,"■ EMERGENCY STOP","#dc2626",self.stop).pack(side="right",padx=4)
        self.status=tk.Label(root,text="● IDLE",bg="#172554",fg="#bfdbfe",font=("Arial",11,"bold"),padx=12,pady=6); self.status.pack(anchor="w",padx=18)
        self.canvas=tk.Canvas(root,width=W,height=H,bg="#e2e8f0",highlightthickness=0); self.canvas.pack(padx=12,pady=10,fill="both",expand=True)
        stats=tk.Frame(root,bg="#0f172a",pady=4); stats.pack(fill="x",padx=12)
        self.statlabels={}
        for k in BINS:
            f=tk.Frame(stats,bg="#1e293b",padx=10,pady=5); f.pack(side="left",expand=True,fill="x",padx=3)
            tk.Label(f,text=k,bg="#1e293b",fg="#94a3b8",font=("Arial",8,"bold")).pack()
            v=tk.Label(f,text="0",bg="#1e293b",fg="white",font=("Arial",15,"bold")); v.pack(); self.statlabels[k]=v
        lf=tk.Frame(root,bg="#111c33",padx=10,pady=7); lf.pack(fill="x",padx=12,pady=8)
        tk.Label(lf,text="LIVE ACTIVITY LOG",bg="#111c33",fg="#cbd5e1").pack(anchor="w")
        self.logbox=tk.Text(lf,height=4,bg="#020617",fg="#86efac",font=("Consolas",9),state="disabled")
        self.logbox.pack(fill="x")
        self.draw(); self.log("System initialized. Press START.")

    def button(self,p,t,c,fn):
        return tk.Button(p,text=t,command=fn,bg=c,fg="white",relief="flat",padx=12,pady=9,font=("Arial",9,"bold"),cursor="hand2")
    def log(self,s):
        self.logbox.config(state="normal"); self.logbox.insert("end",s+"\\n"); self.logbox.see("end"); self.logbox.config(state="disabled")
    def draw(self):
        c=self.canvas; c.delete("all")
        c.create_text(25,22,anchor="w",text="WAREHOUSE FLOOR | LIVE SIMULATION",fill="#0f172a",font=("Arial",13,"bold"))
        c.create_rectangle(45,270,750,390,fill="#475569",outline="#1e293b",width=3)
        c.create_rectangle(55,280,740,380,fill="#1f2937",outline="#94a3b8",width=2)
        for x in range(65,735,42):
            c.create_line(x,330,x+20,330,fill="#e2e8f0",width=3,arrow=tk.LAST)
        c.create_text(390,410,text="MOTORIZED CONVEYOR BELT",fill="#334155",font=("Arial",10,"bold"))
        c.create_rectangle(280,200,350,282,fill="#64748b",outline="#0f172a",width=3)
        c.create_rectangle(294,215,336,275,fill="#cbd5e1",outline="#334155")
        c.create_text(315,185,text="VISION SCANNER",fill="#1e293b",font=("Arial",9,"bold"))
        c.create_text(315,245,text="QR",fill="#0f172a",font=("Arial",11,"bold"))
        c.create_rectangle(580,230,620,282,fill="#f59e0b",outline="#92400e",width=2)
        c.create_line(600,250,650,280,fill="#92400e",width=7)
        c.create_text(600,210,text="AUTO DIVERTER",fill="#1e293b",font=("Arial",9,"bold"))
        c.create_text(900,22,text="DESTINATION BINS",fill="#0f172a",font=("Arial",12,"bold"))
        for k,y in BINS.items():
            col=COLORS["UNKNOWN"] if k=="REJECT" else COLORS[k]
            c.create_rectangle(810,y-25,1050,y+25,fill="#cbd5e1",outline=col,width=3)
            c.create_rectangle(820,y-17,835,y+17,fill=col,outline="")
            c.create_text(850,y,anchor="w",text=k+" BIN",fill="#0f172a",font=("Arial",10,"bold"))
        c.create_text(60,475,anchor="w",text="PROCESS: Detect → Scan → Decide → Divert → Verify",fill="#334155",font=("Arial",10,"bold"))
        c.create_text(60,510,anchor="w",text="SAFETY: Emergency stop = conveyor OFF + diverter CLOSED + alarm ON",fill="#b91c1c",font=("Arial",10,"bold"))
        for p in self.items:
            x,y=p["x"],p["y"]; col=COLORS[p["dest"]]
            c.create_rectangle(x-25,y-18,x+25,y+18,fill=col,outline="#0f172a",width=2)
            c.create_line(x,y-17,x,y+17,fill="white",width=2)
            c.create_text(x,y,text=str(p["id"]),fill="white",font=("Arial",8,"bold"))
    def add(self):
        if self.emergency: self.log("Cannot add package: emergency stop active."); return
        dest=random.choice(list(COLORS))
        self.items.append({"id":self.serial,"dest":dest,"x":85,"y":330,"phase":"belt","speed":random.randint(3,5)})
        self.log(f"PKG-{self.serial} detected at entry. Label: {dest}."); self.serial+=1; self.draw()
    def start(self):
        if self.emergency: messagebox.showwarning("Safety lock","Press RESET after checking the system."); return
        if not self.running:
            self.running=True; self.status.config(text="● RUNNING",bg="#14532d",fg="#bbf7d0")
            if not self.items: self.add()
            self.log("Conveyor ON. Safety checks PASS."); self.tick()
    def pause(self):
        self.running=False
        if self.after_id: self.root.after_cancel(self.after_id); self.after_id=None
        if not self.emergency: self.status.config(text="Ⅱ PAUSED",bg="#78350f",fg="#fef3c7")
        self.log("System paused by operator.")
    def stop(self):
        self.running=False; self.emergency=True
        if self.after_id: self.root.after_cancel(self.after_id); self.after_id=None
        self.status.config(text="■ EMERGENCY STOP ACTIVE",bg="#7f1d1d",fg="#fecaca")
        self.log("EMERGENCY STOP: conveyor OFF | diverter CLOSED | alarm ON.")
        self.draw(); self.canvas.create_rectangle(330,65,760,130,fill="#fee2e2",outline="#dc2626",width=3)
        self.canvas.create_text(545,98,text="EMERGENCY STOP ACTIVE",fill="#b91c1c",font=("Arial",17,"bold"))
    def reset(self):
        self.running=False; self.emergency=False
        if self.after_id: self.root.after_cancel(self.after_id); self.after_id=None
        self.items.clear(); self.counts={k:0 for k in BINS}
        for k,v in self.statlabels.items(): v.config(text="0")
        self.status.config(text="● IDLE",bg="#172554",fg="#bfdbfe")
        self.draw(); self.log("Manual reset accepted. System returned to IDLE.")
    def tick(self):
        if not self.running or self.emergency: return
        for p in list(self.items):
            if p["phase"]=="belt":
                p["x"]+=p["speed"]
                if 310<=p["x"]<310+p["speed"]: self.log(f"Scanner reads PKG-{p['id']}: {p['dest']}.")
                if p["x"]>=650:
                    p["phase"]="chute"; p["target"]=BINS["REJECT" if p["dest"]=="UNKNOWN" else p["dest"]]
                    self.log(f"Diverter routes PKG-{p['id']} to sorting lane.")
            else:
                p["x"]+=3; ty=p["target"]
                p["y"]+=max(-6,min(6,ty-p["y"]))
                if p["x"]>=795:
                    key="REJECT" if p["dest"]=="UNKNOWN" else p["dest"]
                    self.counts[key]+=1; self.statlabels[key].config(text=str(self.counts[key]))
                    self.log(f"Verified PKG-{p['id']} → {key} BIN."); self.items.remove(p)
        self.draw(); self.after_id=self.root.after(45,self.tick)

if __name__=="__main__":
    root=tk.Tk(); app=Warehouse(root); root.mainloop()
