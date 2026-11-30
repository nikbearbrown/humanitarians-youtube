from pathlib import Path
import json
import numpy as np
from manim import *

INK = "#3D3929"
CREAM = "#F2F0E9"
ACCENT = "#D97757"
SOFT = "#625D50"
FONT = "EB Garamond"
UNIT = 1.0

def point(x,y):
    return np.array([x*UNIT,y*UNIT,0.0])

def _portrait_text(s, size, color, width, single_line=False):
    # Measure native Text geometry; wrap whole words without shrinking the type.
    limit = width * UNIT
    def measured(value):
        return Text(value, font=FONT, font_size=size*UNIT, color=color)
    lines = []
    for paragraph in s.split("\n"):
        if single_line:
            if measured(paragraph).width > limit + 1e-8:
                raise ValueError("Single-line portrait text exceeds its allotted width")
            lines.append(paragraph)
            continue
        current = ""
        for word in paragraph.split():
            if measured(word).width > limit + 1e-8:
                raise ValueError("A portrait text token cannot fit at the minimum type size")
            candidate = word if not current else current + " " + word
            if current and measured(candidate).width > limit + 1e-8:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
    rendered = measured("\n".join(lines))
    rendered._hai_raw_text = s
    rendered._hai_nominal_size = size
    rendered._hai_color = color
    rendered._hai_single_line = single_line
    return rendered

def text(s, size=36, color=INK, single_line=False):
    if UNIT < 1 and size <= 68:
        return _portrait_text(s, max(size,48), color, 6.5, single_line)
    rendered = Text(s, font=FONT, font_size=size*UNIT, color=color)
    rendered._hai_raw_text = s
    rendered._hai_nominal_size = size
    rendered._hai_color = color
    rendered._hai_single_line = single_line
    return rendered

def fit(m, width):
    if UNIT < 1 and getattr(m, "_hai_nominal_size", 152) <= 68:
        return _portrait_text(
            m._hai_raw_text, max(m._hai_nominal_size,48), m._hai_color,
            width, m._hai_single_line,
        ).move_to(m.get_center())
    if m.width > width*UNIT:
        m.scale_to_fit_width(width*UNIT)
    return m

def label(s, point, size=28):
    t = text(s, size).move_to(point)
    bg = BackgroundRectangle(t, color=CREAM, fill_opacity=1, buff=.08*UNIT)
    return VGroup(bg, t)

def setup(scene, bid, title):
    global UNIT
    portrait = config.pixel_height > config.pixel_width
    UNIT = .5625 if portrait else 1.0
    config.frame_width = 4.5 if portrait else 14.222222
    config.frame_height = 8
    scene.camera.frame_width = config.frame_width
    scene.camera.frame_height = config.frame_height
    scene.camera.background_color = CREAM
    sheet = json.loads((Path(__file__).parent / "beat_sheet.json").read_text())
    beat = next(b for b in sheet["beats"] if b["beat_id"] == bid)
    duration = float(beat["actual_duration_s"])
    w = 6.7 if portrait else 12.2
    heading = fit(text(title, 44 if portrait else 46), w)
    heading.move_to(point(0, 5.7 if portrait else 3.0))
    bug = text("Humanitarians AI", 48 if portrait else 20, single_line=True)
    if portrait:
        bug.move_to(point(0,-4.86))
    else:
        bug.to_corner(DR,buff=.85)
    source = fit(text("Illustrative network" if portrait else "Illustrative network | Sources: 1956 papers and NetworkX", 48 if portrait else 20, SOFT, single_line=True), w)
    source.move_to(point(0, -4.35 if portrait else -3.15))
    scene.add(heading, bug, source)
    return portrait, duration

def finish(scene, duration):
    remaining = duration - float(scene.renderer.time)
    if remaining > 0:
        scene.wait(remaining)

def network(scene, portrait, show_caps=True):
    coords = {"S": [-2.6, .6, 0], "A": [0, 2.85, 0],
              "B": [0, -1.65, 0], "T": [2.6, .6, 0]} if portrait else {
              "S": [-4.9, 0, 0], "A": [0, 1.5, 0],
              "B": [0, -1.5, 0], "T": [4.9, 0, 0]}
    coords = {k:point(v[0],v[1]) for k,v in coords.items()}
    edges = [("S", "A", 8), ("S", "B", 7), ("A", "T", 3), ("B", "T", 2)]
    arrows, caps, nodes = {}, {}, {}
    for a,b,c in edges:
        ar = Arrow(coords[a], coords[b], buff=.5*UNIT, color=INK,
                   stroke_width=4, max_tip_length_to_length_ratio=.05)
        arrows[(a,b)] = ar
        normal = np.array([-(coords[b][1]-coords[a][1]),
                            coords[b][0]-coords[a][0], 0], dtype=float)
        normal /= np.linalg.norm(normal)
        # Send upper labels outward above the diamond and lower labels below.
        if (a,b) in [("S","B"),("B","T")]:
            if normal[1] > 0: normal *= -1
        elif normal[1] < 0:
            normal *= -1
        caps[(a,b)] = label(str(c), ar.get_center()+normal*.37*UNIT, 32)
    for name,pt in coords.items():
        ring = Circle(radius=.4*UNIT, stroke_color=INK, stroke_width=3,
                      fill_color=CREAM, fill_opacity=1).move_to(pt)
        nodes[name] = VGroup(ring,text(name,34).move_to(pt))
    scene.play(*[Create(ar) for ar in arrows.values()],
               *[FadeIn(n) for n in nodes.values()], run_time=1)
    if show_caps:
        scene.play(*[FadeIn(c) for c in caps.values()],run_time=.7)
    legend = text("S: source                 T: sink", 28)
    legend.move_to(point(0,-2.65 if portrait else -2.35))
    scene.add(legend)
    return coords, arrows, caps, nodes

def flow(scene, portrait, duration):
    coords,arrows,caps,nodes = network(scene,portrait)
    caption = text("Flow amounts",30).move_to(point(0,4.55 if portrait else 2.4))
    scene.add(caption)
    flowlabels=[]
    for route,amount in [([("S","A"),("A","T")],3),([("S","B"),("B","T")],2)]:
        scene.play(*[arrows[e].animate.set_color(ACCENT) for e in route],run_time=.6)
        dots=[Dot(arrows[e].get_start(),radius=.07*UNIT,color=ACCENT) for e in route]
        scene.add(*dots)
        scene.play(*[MoveAlongPath(dot,arrows[e]) for dot,e in zip(dots,route)],run_time=1.4,rate_func=linear)
        scene.remove(*dots)
        for e in route:
            old=caps[e]
            # Preserve "flow / capacity" as an explicit paired numeric label.
            new=label(f"{amount} of {8 if e==('S','A') else 7 if e==('S','B') else 3 if e==('A','T') else 2}",old.get_center(),28)
            scene.play(Transform(old,new),run_time=.4)
    total=text("Achieved flow: 5",42,color=INK).move_to(point(0,-3.5 if portrait else 0))
    scene.play(FadeIn(total),run_time=.6)
    finish(scene,duration)

def cut(scene, portrait, duration):
    coords,arrows,caps,nodes = network(scene,portrait)
    x=2.0 if portrait else 3.25
    boundary=DashedLine(point(x,3.5 if portrait else 2.1),
                        point(x,-2.3 if portrait else -2.1),color=ACCENT,stroke_width=4)
    scene.play(Create(boundary),run_time=1)
    scene.play(arrows[("A","T")].animate.set_color(ACCENT),
               arrows[("B","T")].animate.set_color(ACCENT),run_time=.7)
    bound=fit(text("Cut capacity: 3 + 2 = 5",40,color=INK),6.5 if portrait else 11)
    bound.move_to(point(0,-3.5 if portrait else 0))
    scene.play(FadeIn(bound),run_time=.6)
    scene.wait(max(1,duration*.55-float(scene.renderer.time)))
    other=DashedLine(point(-x,3.5 if portrait else 2.1),
                     point(-x,-2.3 if portrait else -2.1),color=SOFT,stroke_width=3)
    weak=fit(text("Another cut: 8 + 7 = 15",34),6.5 if portrait else 11)
    weak.move_to(point(0,4.35 if portrait else 2.25))
    scene.play(Create(other),FadeIn(weak),run_time=.7)
    scene.wait(1.5)
    scene.play(FadeOut(other),run_time=.6)
    finish(scene,duration)

def proof(scene, portrait, duration):
    centers=[[0,2.8,0],[0,.2,0]] if portrait else [[-3.1,.4,0],[3.1,.4,0]]
    centers=[point(c[0],c[1]) for c in centers]
    groups=[]
    for title,value,center in [("Achievable flow","5",centers[0]),("Cut upper bound","5",centers[1])]:
        box=RoundedRectangle(width=(5.7 if portrait else 5.2)*UNIT,height=2.15*UNIT,corner_radius=.15*UNIT,
                 stroke_width=0,fill_color="#E6E3D9",fill_opacity=1).move_to(center)
        titletext=text(title,34).move_to(box.get_top()+DOWN*.45*UNIT)
        num=text(value,68,color=INK).move_to(box.get_center()+DOWN*.2*UNIT)
        groups.append((box,titletext,num))
    scene.play(Create(groups[0][0]),FadeIn(groups[0][1]),FadeIn(groups[0][2]),run_time=.7)
    scene.wait(1.1)
    scene.play(Create(groups[1][0]),FadeIn(groups[1][1]),FadeIn(groups[1][2]),run_time=.7)
    optimum=text("Optimal flow: 5",48).move_to(point(0,-2.5 if portrait else -1.65))
    scene.play(FadeIn(optimum),run_time=.7)
    theorem=fit(text("Max-flow, min-cut theorem",35),6.5 if portrait else 12)
    theorem.move_to(point(0,-3.4 if portrait else -2.4))
    scene.play(FadeIn(theorem),run_time=.6)
    finish(scene,duration)

def solver(scene, portrait, duration):
    rows=[("maximum_flow","5"),("minimum_cut","5"),("Capacity + conservation","PASS")]
    heading=text("Executed local example",32).move_to(point(0,4.5 if portrait else 2.25))
    scene.add(heading)
    y=2.8 if portrait else 1.2
    for i,(key,value) in enumerate(rows):
        left=fit(text(key,30 if portrait else 35),4.7 if portrait else 7)
        right=text(value,38,color=INK)
        left.move_to(point(-0.65 if portrait else -1.8,y))
        right.move_to(point(2.6 if portrait else 4.2,y))
        line=Line(point(-3.25 if portrait else -5.8,y-(.65 if portrait else .52)),
                  point(3.25 if portrait else 5.8,y-(.65 if portrait else .52)),color=SOFT,stroke_width=1)
        scene.play(FadeIn(left),FadeIn(right),Create(line),run_time=.5)
        scene.wait(.8)
        y-=1.65 if portrait else 1
    rule=fit(text("Directed cut: forward crossings only",35),6.5 if portrait else 12)
    rule.move_to(point(0,-3.3 if portrait else -2.35))
    scene.play(FadeIn(rule),run_time=.6)
    finish(scene,duration)

def takeaway(scene, portrait, duration):
    labels=["Capacity limits","Internal balance","Modelled constraints"]
    scopebox=RoundedRectangle(width=6.5*UNIT,height=(5.3 if portrait else 3.6)*UNIT,corner_radius=.2*UNIT,stroke_color=SOFT).move_to(point(0,1.7 if portrait else .65))
    scene.play(Create(scopebox),run_time=.6)
    items=[]
    for i,name in enumerate(labels):
        t=fit(text(name,34),6)
        t.move_to(point(0,3.5-i*1.3 if portrait else 1.6-i*.9))
        items.append(t)
    dividers=[]
    for i,t in enumerate(items):
        line=Line(point(-2.8,(2.85-i*1.3) if portrait else (1.15-i*.9)),point(2.8,(2.85-i*1.3) if portrait else (1.15-i*.9)),color=SOFT,stroke_width=1)
        dividers.append(line)
        scene.play(FadeIn(t),Create(line),run_time=.45)
        scene.wait(.4)
    note=fit(text("The proof applies to this model.",38,color=INK),6.5 if portrait else 12)
    note.move_to(point(0,-1.5 if portrait else -1.7))
    scene.play(FadeIn(note),run_time=.7)
    scene.wait(max(1,duration*.4-float(scene.renderer.time)))
    scene.play(*[FadeOut(t) for t in items],FadeOut(note),FadeOut(scopebox),*[FadeOut(line) for line in dividers],run_time=.5)
    lines=["Achievable flow", "+ equal-capacity cut", "proves the optimum."]
    final=VGroup(*[fit(text(line,42),6.5 if portrait else 12) for line in lines]).arrange(DOWN,buff=.38*UNIT)
    final.move_to(point(0,.5 if portrait else 0))
    scene.play(FadeIn(final),run_time=.6)
    finish(scene,duration)

class B01NETWORK_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B01NETWORK","The rules of a flow network")
        coords,arrows,caps,nodes=network(self,portrait,False)
        self.play(*[FadeIn(c) for c in caps.values()],run_time=.8)
        caption=fit(text("Each number is a capacity limit.",35),6.5 if portrait else 12)
        caption.move_to(point(0,4.35 if portrait else 2.35))
        self.play(FadeIn(caption),run_time=.5)
        balance=text("At A and B: inflow = outflow",34)
        balance.move_to(point(0,-3.5 if portrait else 0))
        self.play(FadeIn(balance),run_time=.6)
        dot=Dot(arrows[("S","A")].get_start(),radius=.07*UNIT,color=ACCENT)
        self.add(dot)
        self.play(MoveAlongPath(dot,arrows[("S","A")]),run_time=.8)
        self.play(MoveAlongPath(dot,arrows[("A","T")]),run_time=.8)
        self.remove(dot)
        finish(self,duration)

class B02FLOW_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B02FLOW","A feasible flow")
        flow(self,portrait,duration)

class B03CUT_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B03CUT","A cut limits every route")
        cut(self,portrait,duration)

class B04PROOF_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B04PROOF","Matching bounds prove optimality")
        proof(self,portrait,duration)

class B05SOLVER_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B05SOLVER","Check the returned evidence")
        solver(self,portrait,duration)

class B06TAKEAWAY_Diagram(Scene):
    def construct(self):
        portrait,duration=setup(self,"B06TAKEAWAY","A proof for the model")
        takeaway(self,portrait,duration)

class B99CREDIT_Diagram(Scene):
    def construct(self):
        global UNIT
        portrait = config.pixel_height > config.pixel_width
        UNIT = .5625 if portrait else 1.0
        config.frame_width = 4.5 if portrait else 14.222222
        config.frame_height = 8
        self.camera.frame_width = config.frame_width
        self.camera.frame_height = config.frame_height
        self.camera.background_color = CREAM
        # A native framed poster: full presenter and channel credit, no sparse exemption.
        panel = RoundedRectangle(
            width=3.78 if portrait else 12.30,
            height=6.45 if portrait else 5.80,
            corner_radius=.24,
            stroke_color=INK,
            stroke_width=4,
            fill_color="#E6E3D9",
            fill_opacity=1,
        )
        width = 5.9 if portrait else 10.7
        lines = ["Poojith K.", "Humanitarians AI", "@HumanitariansAI"]
        offsets = [1.88, 0, -1.88] if portrait else [1.75, 0, -1.75]
        labels = [
            fit(text(line, 152 if portrait else 140), width).move_to(
                panel.get_center() + UP * offset)
            for line, offset in zip(lines, offsets)
        ]
        half_rule = 1.35 if portrait else 4.9
        rule_offsets = [.94, -.94] if portrait else [.875, -.875]
        rules = [
            Line(panel.get_center() + UP * offset + LEFT * half_rule,
                 panel.get_center() + UP * offset + RIGHT * half_rule,
                 color=ACCENT, stroke_width=2)
            for offset in rule_offsets
        ]
        self.add(panel, *labels, *rules)
        self.wait(3)
