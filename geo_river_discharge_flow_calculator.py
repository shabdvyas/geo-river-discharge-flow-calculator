# Manning: v = (1/n) * R^(2/3) * S^(1/2); Q = A*v
CHANNELS=[("Hill stream",3,0.5,0.04,0.01),("Village canal",2,1.0,0.025,0.001),("Wide river",60,4.0,0.03,0.0002),("Concrete drain",1.2,0.6,0.013,0.005)]
def area(w,d): return w*d
def hydraulic_radius(w,d): return area(w,d)/(w+2*d)  # wetted perimeter, rectangular
def manning_velocity(w,d,n,slope): return (1/n)*hydraulic_radius(w,d)**(2/3)*slope**0.5
def discharge(w,d,n,slope): return area(w,d)*manning_velocity(w,d,n,slope)
def main():
    for name,w,d,n,s in CHANNELS:
        q=discharge(w,d,n,s)
        print(f"{name:<16} {w}m x {d}m  v={manning_velocity(w,d,n,s):.2f} m/s  Q={q:.3f} m3/s ({q*1000:,.0f} L/s)")
    assert area(2,1)==2
    assert manning_velocity(2,1,0.025,0.004)>manning_velocity(2,1,0.025,0.001)
    assert abs(discharge(2,1,0.025,0.001)-2*manning_velocity(2,1,0.025,0.001))<1e-9
    print("Self-check passed.")
if __name__=="__main__": main()
