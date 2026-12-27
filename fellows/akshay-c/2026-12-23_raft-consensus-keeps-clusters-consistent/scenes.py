# -*- coding: utf-8 -*-
from manim import *
import numpy as np

# 16:9 Landscape 4K Canvas
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 24
config.frame_width = 16
config.frame_height = 9

BG = "#111111"
FG = "#F2EEE8"
ACCENT = "#C46F4B"
MUTED = "#777777"
GOOD = "#78A083"
BAD = "#B65C5C"
BLUE = "#5C8BB6"
BORDER = "#5D584F"


class BrutalistScene(Scene):

    def setup(self):
        self.camera.background_color = BG

    def heading(self, text):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 36 and current:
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

        if title.width > 12.4:
            title.scale_to_fit_width(12.4)

        title.move_to(UP * 3.45)

        rule = Line(
            LEFT * 6.2,
            RIGHT * 6.2,
            color=ACCENT,
            stroke_width=5
        ).next_to(title, DOWN, buff=0.16)

        return VGroup(title, rule)

    def caption(self, text, color=MUTED):
        t = Text(text, font="Georgia", font_size=30, color=color, weight=BOLD)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        t.move_to(DOWN * 3.40)
        return t

    def box(self, label, width=2.8, height=1.1, color=FG, border_color=BORDER, font_size=26, fill_color=BG, fill_opacity=0.9):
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
        max_text_width = width - 0.35
        if text.width > max_text_width:
            text.scale_to_fit_width(max_text_width)
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def badge(self, label, color=ACCENT, font_size=24):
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


class B00_SplitBrainChaos(BrutalistScene):
    def construct(self):
        h = self.heading("Network Partitions Cause Split-Brain")
        self.play(FadeIn(h), run_time=0.8)

        c1 = self.box("Client 1\nWRITE X = 1", width=2.7, height=1.2, color=BLUE)
        c1.move_to(LEFT * 4.5 + UP * 1.4)
        n_a = self.box("Node A (Leader)\nState: X = 1", width=3.1, height=1.3, color=BLUE)
        n_a.move_to(LEFT * 4.5 + DOWN * 0.8)

        c2 = self.box("Client 2\nWRITE X = 2", width=2.7, height=1.2, color=ACCENT)
        c2.move_to(RIGHT * 4.5 + UP * 1.4)
        n_b = self.box("Node B (Leader)\nState: X = 2", width=3.1, height=1.3, color=ACCENT)
        n_b.move_to(RIGHT * 4.5 + DOWN * 0.8)

        part_line = DashedLine(UP * 2.1, DOWN * 2.0, color=BAD, stroke_width=5)
        part_badge = self.badge("NETWORK PARTITION", color=BAD).move_to(UP * 0.3)

        self.play(FadeIn(c1), FadeIn(n_a), FadeIn(c2), FadeIn(n_b), run_time=1.0)
        a1 = Arrow(c1.get_bottom(), n_a.get_top(), color=BLUE, buff=0.12, stroke_width=4)
        a2 = Arrow(c2.get_bottom(), n_b.get_top(), color=ACCENT, buff=0.12, stroke_width=4)
        self.play(Create(part_line), FadeIn(part_badge), Create(a1), Create(a2), run_time=1.4)

        conflict = self.badge("X = 1  vs  X = 2  (CORRUPT)", color=BAD).move_to(DOWN * 2.2)
        self.play(FadeIn(conflict), run_time=1.0)

        cap = self.caption("Two leaders accepting conflicting writes break cluster consistency", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B01_RaftNodeRoles(BrutalistScene):
    def construct(self):
        h = self.heading("Raft Decomposes Consensus into 3 Roles")
        self.play(FadeIn(h), run_time=0.8)

        follower = self.box("FOLLOWER\nPassive Replica", width=3.4, height=1.4, color=BLUE)
        follower.move_to(LEFT * 4.5 + UP * 0.2)
        candidate = self.box("CANDIDATE\nRequests Votes", width=3.4, height=1.4, color=ACCENT)
        candidate.move_to(ORIGIN + UP * 0.2)
        leader = self.box("LEADER\nHandles All Writes", width=3.4, height=1.4, color=GOOD)
        leader.move_to(RIGHT * 4.5 + UP * 0.2)

        self.play(FadeIn(follower), FadeIn(candidate), FadeIn(leader), run_time=1.0)

        a1 = Arrow(follower.get_right(), candidate.get_left(), color=ACCENT, buff=0.15, stroke_width=4)
        b1 = self.badge("Timeout", color=ACCENT).next_to(a1, UP, buff=0.18)

        a2 = Arrow(candidate.get_right(), leader.get_left(), color=GOOD, buff=0.15, stroke_width=4)
        b2 = self.badge("Majority", color=GOOD).next_to(a2, UP, buff=0.18)

        self.play(Create(a1), FadeIn(b1), run_time=1.2)
        self.play(Create(a2), FadeIn(b2), run_time=1.2)

        step_down = CurvedArrow(leader.get_bottom() + DOWN * 0.1, follower.get_bottom() + DOWN * 0.1, angle=-0.45, color=MUTED, stroke_width=3.5)
        b3 = self.badge("Higher Term Discovered", color=MUTED).next_to(step_down, DOWN, buff=0.12)
        self.play(Create(step_down), FadeIn(b3), run_time=1.2)

        cap = self.caption("Every server is always a Follower, Candidate, or Leader", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.8)


class B02_RandomizedElection(BrutalistScene):
    def construct(self):
        h = self.heading("Randomized Timeouts Trigger Election")
        self.play(FadeIn(h), run_time=0.8)

        n1 = self.box("Node 1\nTimer: 150 ms", width=3.2, height=1.3, color=ACCENT)
        n1.move_to(LEFT * 4.4 + UP * 1.2)
        n2 = self.box("Node 2\nTimer: 240 ms", width=3.2, height=1.3, color=MUTED)
        n2.move_to(LEFT * 4.4 + DOWN * 0.3)
        n3 = self.box("Node 3\nTimer: 290 ms", width=3.2, height=1.3, color=MUTED)
        n3.move_to(LEFT * 4.4 + DOWN * 1.8)

        cand = self.box("Node 1 -> CANDIDATE\nTerm = 2", width=3.8, height=1.4, color=ACCENT)
        cand.move_to(RIGHT * 0.6 + UP * 0.2)
        rv = self.box("RequestVote RPC\nSent to Cluster", width=3.6, height=1.4, color=GOOD)
        rv.move_to(RIGHT * 4.8 + UP * 0.2)

        self.play(FadeIn(n1), FadeIn(n2), FadeIn(n3), run_time=1.0)
        b_exp = self.badge("WAKES FIRST", color=ACCENT).next_to(n1, UP, buff=0.12)
        self.play(FadeIn(b_exp), run_time=0.8)

        a1 = Arrow(n1.get_right(), cand.get_left() + UP * 0.2, color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(a1), FadeIn(cand), run_time=1.2)

        a2 = Arrow(cand.get_right(), rv.get_left(), color=GOOD, buff=0.15, stroke_width=4)
        self.play(Create(a2), FadeIn(rv), run_time=1.2)

        cap = self.caption("Randomized 150-300 ms timers prevent simultaneous split votes", color=ACCENT)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.2)


class B03_MajorityQuorumVote(BrutalistScene):
    def construct(self):
        h = self.heading("Strict Majority Guarantees Single Leader")
        self.play(FadeIn(h), run_time=0.8)

        cand = self.box("Node 1 (Candidate)\nSelf Vote: 1", width=3.4, height=1.3, color=GOOD)
        cand.move_to(LEFT * 4.3 + UP * 0.2)

        f2 = self.box("Node 2\nVote: YES", width=2.8, height=1.0, color=GOOD)
        f2.move_to(ORIGIN + UP * 1.4)
        f3 = self.box("Node 3\nVote: YES", width=2.8, height=1.0, color=GOOD)
        f3.move_to(ORIGIN + UP * 0.0)
        f4 = self.box("Node 4\nUnreachable", width=2.8, height=1.0, color=MUTED)
        f4.move_to(ORIGIN + DOWN * 1.4)

        quorum = self.box("3 / 5 Votes\nLEADER ELECTED", width=3.4, height=1.5, color=GOOD)
        quorum.move_to(RIGHT * 4.3 + UP * 0.2)

        self.play(FadeIn(cand), FadeIn(f2), FadeIn(f3), FadeIn(f4), run_time=1.0)
        a1 = Arrow(cand.get_right(), f2.get_left(), color=GOOD, buff=0.12, stroke_width=3.5)
        a2 = Arrow(cand.get_right(), f3.get_left(), color=GOOD, buff=0.12, stroke_width=3.5)
        self.play(Create(a1), Create(a2), run_time=1.2)

        a3 = Arrow(f3.get_right(), quorum.get_left(), color=GOOD, buff=0.15, stroke_width=4)
        self.play(Create(a3), FadeIn(quorum), run_time=1.2)

        cap = self.caption("Any two majorities overlap, so only one leader wins per term", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B04_LeaderHeartbeats(BrutalistScene):
    def construct(self):
        h = self.heading("Heartbeats Maintain Leader Authority")
        self.play(FadeIn(h), run_time=0.8)

        leader = self.box("LEADER (Term 2)\nPeriodic Broadcast", width=3.6, height=1.4, color=GOOD)
        leader.move_to(LEFT * 4.4 + UP * 0.2)

        f1 = self.box("Follower 1\nTimer Reset", width=3.2, height=1.0, color=BLUE)
        f1.move_to(RIGHT * 2.5 + UP * 1.5)
        f2 = self.box("Follower 2\nTimer Reset", width=3.2, height=1.0, color=BLUE)
        f2.move_to(RIGHT * 2.5 + UP * 0.2)
        f3 = self.box("Follower 3\nTimer Reset", width=3.2, height=1.0, color=BLUE)
        f3.move_to(RIGHT * 2.5 + DOWN * 1.1)

        self.play(FadeIn(leader), FadeIn(f1), FadeIn(f2), FadeIn(f3), run_time=1.0)

        a1 = Arrow(leader.get_right(), f1.get_left(), color=GOOD, buff=0.15, stroke_width=3.5)
        a2 = Arrow(leader.get_right(), f2.get_left(), color=GOOD, buff=0.15, stroke_width=3.5)
        a3 = Arrow(leader.get_right(), f3.get_left(), color=GOOD, buff=0.15, stroke_width=3.5)
        hb = self.badge("AppendEntries (Heartbeat)", color=GOOD).move_to(LEFT * 0.8 + UP * 1.6)

        self.play(Create(a1), Create(a2), Create(a3), FadeIn(hb), run_time=1.4)

        cap = self.caption("Empty AppendEntries RPCs reset follower timers and block new elections", color=BLUE)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.8)


class B05_TwoPhaseLogReplication(BrutalistScene):
    def construct(self):
        h = self.heading("Two-Phase Log Replication & Commit")
        self.play(FadeIn(h), run_time=0.8)

        client = self.box("Client\nSET x = 42", width=2.5, height=1.2, color=BLUE)
        client.move_to(LEFT * 5.0 + UP * 0.3)

        leader = self.box("Leader Log\n[1: x=42]", width=3.0, height=1.3, color=ACCENT)
        leader.move_to(LEFT * 1.2 + UP * 0.3)

        followers = self.box("Followers (3/5)\nACK Written", width=3.2, height=1.3, color=GOOD)
        followers.move_to(RIGHT * 2.8 + UP * 1.2)

        commit = self.box("COMMITTED\nReply: OK", width=3.0, height=1.3, color=GOOD)
        commit.move_to(RIGHT * 2.8 + DOWN * 1.0)

        self.play(FadeIn(client), FadeIn(leader), run_time=1.0)
        a1 = Arrow(client.get_right(), leader.get_left(), color=BLUE, buff=0.12, stroke_width=4)
        self.play(Create(a1), run_time=0.9)

        a2 = Arrow(leader.get_right() + UP * 0.2, followers.get_left(), color=ACCENT, buff=0.12, stroke_width=4)
        self.play(Create(a2), FadeIn(followers), run_time=1.2)

        a3 = Arrow(followers.get_bottom(), commit.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a3), FadeIn(commit), run_time=1.2)

        cap = self.caption("Entries commit only after a majority of nodes persist them", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.9)


class B06_TermLogSafety(BrutalistScene):
    def construct(self):
        h = self.heading("Term Fencing & Log Completeness Safety")
        self.play(FadeIn(h), run_time=0.8)

        stale = self.box("Stale Leader\nTerm = 1", width=3.2, height=1.3, color=BAD)
        stale.move_to(LEFT * 4.4 + UP * 1.0)
        short_cand = self.box("Outdated Candidate\nMissing Entries", width=3.4, height=1.3, color=BAD)
        short_cand.move_to(LEFT * 4.4 + DOWN * 1.0)

        follower = self.box("Follower\nCurrent Term = 3", width=3.4, height=1.5, color=BLUE)
        follower.move_to(RIGHT * 0.4 + UP * 0.0)

        outcome = self.box("REJECTED\nSafety Preserved", width=3.2, height=1.5, color=GOOD)
        outcome.move_to(RIGHT * 4.6 + UP * 0.0)

        self.play(FadeIn(stale), FadeIn(short_cand), FadeIn(follower), run_time=1.0)

        a1 = Arrow(stale.get_right(), follower.get_left() + UP * 0.3, color=BAD, buff=0.15, stroke_width=4)
        a2 = Arrow(short_cand.get_right(), follower.get_left() + DOWN * 0.3, color=BAD, buff=0.15, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.2)

        a3 = Arrow(follower.get_right(), outcome.get_left(), color=GOOD, buff=0.15, stroke_width=4)
        self.play(Create(a3), FadeIn(outcome), run_time=1.2)

        cap = self.caption("Nodes reject older terms and candidates without complete logs", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B07_ProductionRaftSystems(BrutalistScene):
    def construct(self):
        h = self.heading("Raft Powers Modern Distributed Systems")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("etcd\nKubernetes State", width=3.6, height=1.5, color=BLUE)
        p1.move_to(LEFT * 4.3 + UP * 0.4)

        p2 = self.box("Consul\nService Discovery", width=3.6, height=1.5, color=ACCENT)
        p2.move_to(ORIGIN + UP * 0.4)

        p3 = self.box("CockroachDB\nDistributed SQL", width=3.6, height=1.5, color=GOOD)
        p3.move_to(RIGHT * 4.3 + UP * 0.4)

        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3), run_time=1.2)

        summary = self.badge("Strong Consistency  |  Automatic Failover  |  Quorum Safety", color=FG).move_to(DOWN * 1.4)
        self.play(FadeIn(summary), run_time=1.0)

        cap = self.caption("Raft turns complex consensus into understandable, reliable infrastructure", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.2)
