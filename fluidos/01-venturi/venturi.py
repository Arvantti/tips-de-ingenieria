"""Venturi horizontal ideal más una válvula virtual. No opera equipos reales."""
import argparse
import csv
import math
from pathlib import Path

def measures(q, d1=.08, d2=.04, rho=1000):
    if q < 0 or not 0 < d2 <= d1:
        raise ValueError("Caudal y diámetros fuera de rango")
    a1, a2 = (math.pi * d*d / 4 for d in (d1, d2))
    v1, v2 = q / a1, q / a2
    return v1, v2, rho * (v2*v2 - v1*v1) / 2000

def simulate(setpoint=8, closed_loop=True, seconds=70):
    """q en L/s; una válvula ideal mueve q hacia apertura × capacidad."""
    if not 0 < setpoint <= 10:
        raise ValueError("Consigna didáctica: más de cero y hasta 10 L/s")
    q, rows = 0., []
    for t in range(seconds + 1):
        # A los 30 s baja la capacidad de la fuente: perturbación sintética.
        capacity = 20 if t < 30 else 12
        u = min(1., max(0., setpoint/20 + (.22*(setpoint-q) if closed_loop else 0)))
        _, _, dp = measures(q/1000)
        rows.append((t,q,u,dp))
        q += .12 * (capacity*u-q)
    return rows

def chart(a, b, goal):
    def points(seq): return " ".join(f"{60+8*t},{295-20*q:.1f}" for t,q,_,_ in seq)
    y=295-20*goal
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="370" viewBox="0 0 720 370">
<rect width="720" height="370" fill="#111827"/><g fill="white" font-family="system-ui"><text x="60" y="30" font-size="22">Venturi virtual · ¿qué hace el control?</text><text x="60" y="52" font-size="13">Caudal (L/s) contra tiempo (s) · modelo didáctico</text>
<text x="60" y="347" font-size="15" fill="#5eead4">Con control P</text><text x="225" y="347" font-size="15" fill="#fbbf24">Válvula fija</text><text x="430" y="347" font-size="15">A los 30 s baja la capacidad</text>
{''.join(f'<text x="33" y="{300-20*q}">{q}</text><path d="M60 {295-20*q}H620" stroke="#344156"/>' for q in range(0,12,2))}
{''.join(f'<text x="{54+8*t}" y="320">{t}</text>' for t in range(0,71,10))}
</g><path d="M300 63V295" stroke="#aebed2" stroke-dasharray="6 6"/><path d="M60 {y}H620" stroke="white" stroke-dasharray="6 6"/><polyline points="{points(a)}" fill="none" stroke="#5eead4" stroke-width="4"/><polyline points="{points(b)}" fill="none" stroke="#fbbf24" stroke-width="4"/></svg>'''

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--meta",type=float,default=8,help="Consigna de caudal en L/s")
    p.add_argument("--salida",type=Path,default=Path("."))
    args=p.parse_args()
    a,b=simulate(args.meta),simulate(args.meta,False)
    args.salida.mkdir(parents=True,exist_ok=True)
    with (args.salida/"venturi.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(("segundo","caudal_control_L_s","caudal_fijo_L_s","valvula_control_pct","dP_control_kPa"))
        w.writerows((x[0],round(x[1],3),round(z[1],3),round(100*x[2],2),round(x[3],3)) for x,z in zip(a,b))
    (args.salida/"venturi.svg").write_text(chart(a,b,args.meta))
    v1,v2,dp=measures(math.pi*.08**2/4)
    print(f"Venturi ideal: {v1:.1f} → {v2:.1f} m/s; caída {dp:.1f} kPa.")
    print(f"Después de la perturbación: fijo {b[-1][1]:.2f}, control P {a[-1][1]:.2f}, meta {args.meta:g} L/s.")

if __name__=="__main__":
    main()
