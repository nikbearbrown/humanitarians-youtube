# -*- coding: utf-8 -*-
from manim import *
import numpy as np

# 9:16 Portrait 4K Canvas
config.pixel_width = 2160
config.pixel_height = 3840
config.frame_rate = 24
config.frame_width = 9
config.frame_height = 16

BG = "#111111"
FG = "#F2EEE8"
ACCENT = "#C46F4B"
MUTED = "#777777"
GOOD = "#78A083"
BAD = "#B65C5C"
BLUE = "#5C8BB6"
BORDER = "#5D584F"


class BrutalistPortraitScene(Scene):

    def setup(self):
        self.camera.background_color = BG

    def heading(self, text):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 20 and current:
                lines.append(" ".join(current))
                current = [word]
            else:
                current.append(word)
        if current:
            lines.append(" ".join(current))

        title = VGroup(*[
            Text(line, font="Georgia", font_size=34, color=FG, weight=BOLD)
            for line in lines
        ]).arrange(DOWN, buff=0.10)

        if title.width > 6.2:
            title.scale_to_fit_width(6.2)

        title.move_to(UP * 6.0)

        rule = Line(
            LEFT * 3.1,
            RIGHT * 3.1,
            color=ACCENT,
            stroke_width=4
        ).next_to(title, DOWN, buff=0.16)

        return VGroup(title, rule)

    def caption(self, text, color=MUTED):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 28 and current:
                lines.append(" ".join(current))
                current = [word]
            else:
                current.append(word)
        if current:
            lines.append(" ".join(current))

        t = VGroup(*[
            Text(line, font="Georgia", font_size=30, color=color, weight=BOLD)
            for line in lines
        ]).arrange(DOWN, buff=0.08)

        if t.width > 6.2:
            t.scale_to_fit_width(6.2)

        t.move_to(DOWN * 5.0)
        return t

    def box(self, label, width=5.8, height=1.35, color=FG, border_color=BORDER, font_size=28, fill_color=BG, fill_opacity=0.9):
        rect = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.08,
            stroke_color=border_color,
            stroke_width=3,
            fill_color=fill_color,
            fill_opacity=fill_opacity
        )
        text = Text(label, font="Georgia", font_size=font_size, color=color, weight=BOLD)
        max_text_width = width - 0.45
        if text.width > max_text_width:
            text.scale_to_fit_width(max_text_width)
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def badge(self, label, color=ACCENT, font_size=26):
        text = Text(label, font="Arial", font_size=font_size, color=color, weight=BOLD)
        rect = RoundedRectangle(
            width=text.width + 0.45,
            height=text.height + 0.28,
            corner_radius=0.06,
            stroke_color=BORDER,
            stroke_width=2.5,
            fill_color=BG,
            fill_opacity=0.9
        )
        text.move_to(rect.get_center())
        return VGroup(rect, text)


class B00_SplitBrainChaos(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Network Partitions Cause Split-Brain")
        self.play(FadeIn(h), run_time=0.8)

        n_a = self.box("Node A (Leader)\nWrite: X = 1", width=3.3, height=1.5, color=BLUE)
        n_b = self.box("Node B (Leader)\nWrite: X = 2", width=3.3, height=1.5, color=ACCENT)
        row = VGroup(n_a, n_b).arrange(RIGHT, buff=0.4).move_to(UP * 2.8)

        part = self.badge("NETWORK PARTITION", color=BAD).move_to(UP * 0.7)
        out = self.box("Divergent Cluster State\nX = 1  vs  X = 2", width=5.8, height=1.5, color=BAD)
        out.move_to(DOWN * 1.5)

        self.play(FadeIn(row), FadeIn(part), run_time=1.0)
        a1 = Arrow(n_a.get_bottom(), out.get_top() + LEFT * 1.2, color=BLUE, buff=0.15, stroke_width=4)
        a2 = Arrow(n_b.get_bottom(), out.get_top() + RIGHT * 1.2, color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(a1), Create(a2), FadeIn(out), run_time=1.4)

        cap = self.caption("Two leaders accepting conflicting writes break cluster consistency", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B01_RaftNodeRoles(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Raft Decomposes Consensus into 3 Roles")
        self.play(FadeIn(h), run_time=0.8)

        f = self.box("1. FOLLOWER\nPassive Replica", width=5.8, height=1.4, color=BLUE)
        c = self.box("2. CANDIDATE\nRequests Votes", width=5.8, height=1.4, color=ACCENT)
        l = self.box("3. LEADER\nHandles All Writes", width=5.8, height=1.4, color=GOOD)
        stack = VGroup(f, c, l).arrange(DOWN, buff=0.75).move_to(UP * 0.7)

        self.play(FadeIn(f), FadeIn(c), FadeIn(l), run_time=1.0)
        a1 = Arrow(f.get_bottom(), c.get_top(), color=ACCENT, buff=0.1, stroke_width=4)
        a2 = Arrow(c.get_bottom(), l.get_top(), color=GOOD, buff=0.1, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.4)

        cap = self.caption("Every server is always a Follower, Candidate, or Leader", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B02_RandomizedElection(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Randomized Timeouts Trigger Election")
        self.play(FadeIn(h), run_time=0.8)

        t1 = self.box("Node 1: 150 ms (First!)", width=5.8, height=1.2, color=ACCENT)
        t2 = self.box("Node 2: 240 ms (Waiting)", width=5.8, height=1.2, color=MUTED)
        t3 = self.box("Node 3: 290 ms (Waiting)", width=5.8, height=1.2, color=MUTED)
        timers = VGroup(t1, t2, t3).arrange(DOWN, buff=0.35).move_to(UP * 2.0)

        rv = self.box("Node 1 -> Candidate\nRequestVote (Term 2)", width=6.2, height=1.5, color=GOOD, font_size=30)
        rv.move_to(DOWN * 1.8)

        self.play(FadeIn(timers), run_time=1.0)
        a1 = Arrow(timers.get_bottom(), rv.get_top(), color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(a1), FadeIn(rv), run_time=1.4)

        cap = self.caption("Randomized 150-300 ms timers prevent simultaneous split votes", color=ACCENT)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B03_MajorityQuorumVote(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Strict Majority Guarantees Single Leader")
        self.play(FadeIn(h), run_time=0.8)

        cand = self.box("Candidate (Node 1)\nSelf Vote: 1", width=5.8, height=1.35, color=GOOD)
        cand.move_to(UP * 3.1)

        votes = self.box("Followers Grant Votes\nNode 2 + Node 3 = +2", width=5.8, height=1.35, color=BLUE)
        votes.move_to(UP * 0.7)

        quorum = self.box("3 / 5 Majority Reached\nLEADER ELECTED", width=5.8, height=1.45, color=GOOD)
        quorum.move_to(DOWN * 1.8)

        self.play(FadeIn(cand), FadeIn(votes), run_time=1.0)
        a1 = Arrow(cand.get_bottom(), votes.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        a2 = Arrow(votes.get_bottom(), quorum.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), FadeIn(quorum), run_time=1.4)

        cap = self.caption("Any two majorities overlap, so only one leader wins per term", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B04_LeaderHeartbeats(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Heartbeats Maintain Leader Authority")
        self.play(FadeIn(h), run_time=0.8)

        leader = self.box("LEADER (Term 2)\nPeriodic AppendEntries", width=5.8, height=1.45, color=GOOD)
        leader.move_to(UP * 2.9)

        hb = self.badge("EMPTY HEARTBEAT RPC", color=GOOD).move_to(UP * 0.8)

        followers = self.box("All Followers\nReset Election Timers", width=5.8, height=1.45, color=BLUE)
        followers.move_to(DOWN * 1.4)

        self.play(FadeIn(leader), run_time=1.0)
        a1 = Arrow(leader.get_bottom(), hb.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        a2 = Arrow(hb.get_bottom(), followers.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a1), FadeIn(hb), Create(a2), FadeIn(followers), run_time=1.4)

        cap = self.caption("Empty AppendEntries RPCs reset follower timers and block new elections", color=BLUE)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B05_TwoPhaseLogReplication(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Two-Phase Log Replication & Commit")
        self.play(FadeIn(h), run_time=0.8)

        s1 = self.box("1. Client -> Leader\nAppend [x = 42]", width=5.8, height=1.35, color=BLUE)
        s2 = self.box("2. Replicate to Followers\nMajority ACK (3 / 5)", width=5.8, height=1.35, color=ACCENT)
        s3 = self.box("3. Leader Commits Entry\nReply OK to Client", width=5.8, height=1.35, color=GOOD)
        stack = VGroup(s1, s2, s3).arrange(DOWN, buff=0.65).move_to(UP * 0.6)

        self.play(FadeIn(s1), run_time=0.8)
        a1 = Arrow(s1.get_bottom(), s2.get_top(), color=ACCENT, buff=0.1, stroke_width=4)
        self.play(Create(a1), FadeIn(s2), run_time=1.0)
        a2 = Arrow(s2.get_bottom(), s3.get_top(), color=GOOD, buff=0.1, stroke_width=4)
        self.play(Create(a2), FadeIn(s3), run_time=1.0)

        cap = self.caption("Entries commit only after a majority of nodes persist them", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.6)


class B06_TermLogSafety(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Term Fencing & Log Completeness Safety")
        self.play(FadeIn(h), run_time=0.8)

        stale = self.box("Stale Leader (Term 1)\nOld RPC Request", width=5.8, height=1.35, color=BAD)
        stale.move_to(UP * 3.0)

        follower = self.box("Follower (Term 3)\nChecks Term & Log", width=5.8, height=1.35, color=BLUE)
        follower.move_to(UP * 0.6)

        outcome = self.box("REJECTED\nSafety Preserved", width=5.8, height=1.35, color=GOOD)
        outcome.move_to(DOWN * 1.8)

        self.play(FadeIn(stale), FadeIn(follower), run_time=1.0)
        a1 = Arrow(stale.get_bottom(), follower.get_top(), color=BAD, buff=0.12, stroke_width=4)
        a2 = Arrow(follower.get_bottom(), outcome.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), FadeIn(outcome), run_time=1.4)

        cap = self.caption("Nodes reject older terms and candidates without complete logs", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B07_ProductionRaftSystems(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Raft Powers Modern Distributed Systems")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("etcd: Kubernetes State", width=6.2, height=1.35, color=BLUE, font_size=30)
        p2 = self.box("Consul: Service Discovery", width=6.2, height=1.35, color=ACCENT, font_size=30)
        p3 = self.box("CockroachDB: Distributed SQL", width=6.2, height=1.35, color=GOOD, font_size=30)
        stack = VGroup(p1, p2, p3).arrange(DOWN, buff=0.6).move_to(UP * 0.6)

        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3), run_time=1.4)

        cap = self.caption("Raft turns complex consensus into reliable infrastructure", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(7.0)
