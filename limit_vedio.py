from manim import *
import numpy as np

#manim -p .venv\limit_vedio.py


class Test(Scene):
    def construct(self):
        # tex
        # problem_intro
        problem = MathTex(r"\lim_{x \to +\infty} x[\frac{1}{e} - (\frac{x}{1 + x})^x]").scale(1.3).set_color(GREEN)

        self.play(Create(problem))
        self.wait()
        self.play(FadeOut(problem))
        self.wait()

        # wrong_example
        exam1 = [
            r"\lim_{x \to +\infty} x[\frac{1}{e} - (\frac{x}{1 + x})^x]",
            r"\lim_{x \to +\infty} x[\frac{1}{e} - (1 - \frac{1}{1 + x})^{-(x + 1)\frac{-x}{x + 1}}]",
            r"\lim_{x \to +\infty} x[\frac{1}{e} - (1 + \frac{1}{-(x + 1)})^{-(x + 1)\frac{-x}{x + 1}}]",
            r"\lim_{x \to +\infty} x\left\{\frac{1}{e} - [(1 + \frac{1}{-(x + 1)})^{-(x + 1)}]^{\frac{-x}{x + 1}}\right\}",
            r"\lim_{x \to +\infty} x\left\{\frac{1}{e} - [(1 + \frac{1}{-(x + 1)})^{-(x + 1)}]^{\frac{-x}{x + 1}}\right\}",
            r"\lim_{x \to +\infty} x(\frac{1}{e} - e^{\frac{-x}{x + 1}})",
            r"\lim_{x \to +\infty} \frac{x}{e}(1 - e^{\frac{1}{x + 1}})",
            r"\lim_{t \to 0} (\frac{1}{te} - 1)(-t - o(t^2))",
            r"\lim_{t \to 0} (\frac{1}{te} - 1)(-t - o(t^2)) = -\frac{1}{e}"
        ]
        a = MathTex(r"\lim_{x \to +\infty} (1 + \frac{1}{x})^x=e").set_color(YELLOW).to_edge(DOWN)
        a1 = VGroup(
        MathTex(r"e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots + \frac{x^n}{n!} + \cdots"),
        MathTex(r"t = \frac{1}{x + 1}")
        ).arrange(DOWN, buff=0.3).set_color(YELLOW).to_edge(DOWN)
        current1 = MathTex(exam1[0]).scale(1.15).set_color(ORANGE).shift(UP)

        self.play(Write(current1))
        self.wait()
        for i in range(len(exam1) - 1):
            if i == 6:  # 在第7步时显示辅助公式
                self.play(FadeOut(a))
                self.play(FadeIn(a1, shift=UP))
                self.wait()
            next_formula = MathTex(exam1[i + 1]).scale(1.15).set_color(ORANGE).shift(UP)
            next_formula.move_to(current1.get_center())
            self.play(ReplacementTransform(current1, next_formula))
            if i==3:
                self.play(FadeIn(a, shift=UP))
            self.wait(1)
            current1 = next_formula
        self.wait(2)
        self.play(FadeOut(current1), FadeOut(a1))

        #proposition1
        p1=VGroup(
        Text("若一函数",font_size=34),
        MathTex("f(x)"),
        Text("在",font_size=34),
        MathTex("x_0"),
        Text("处存在极限",font_size=34),
        ).arrange(RIGHT,buff=0.1)

        p=VGroup(p1,
        MathTex(r"\lim_{x \to x_0} f(x) = A"),
        Text(r"下列等式何时成立？",font_size=34),
        MathTex(r"\lim_{x \to x_0} ln(f(x)) = ln(\lim_{x \to x_0} f(x))")
        ).arrange(DOWN,buff=0.1)
        b1=MathTex(r"\lim_{x \to x_0} ln(f(x)) = ln(A)").set_color(YELLOW).to_edge(DOWN)
        b2=MathTex(r"\lim_{x \to x_0} ln(\lim_{x \to x_0} f(x)) = ln(A)").move_to(p[3].get_center())
        self.play(Write(p),run_time=2)
        self.wait()
        self.play(FadeIn(b1,shift=UP))
        self.wait()
        self.play(Transform(p[3], b2))
        self.wait(1.5)
        self.play(FadeOut(p,b1))
        self.wait()

        #process1 
        
        p2=VGroup(MathTex(r"\forall \varepsilon_0 > 0, \exists \delta_0 > 0, \forall x \in (x_0 - \delta_0, x_0 + \delta_0)"),
        MathTex(r"\text{ s.t. } \lvert f(x) - A \rvert < \varepsilon_0")
        ).arrange(DOWN,buff=0.1)
        c1=MathTex(r"A - \varepsilon_0 < f(x) < A + \varepsilon_0").move_to(p2[1].get_center())
        p3=VGroup(
        MathTex(r"\forall \varepsilon > 0, \exists \delta > 0, \forall x \in (x_0 - \delta, x_0 + \delta)"),
        MathTex(r"\text{ s.t. } \lvert ln(f(x)) - ln(A) \rvert < \varepsilon")
        ).arrange(DOWN,buff=0.1)
        c2=MathTex(r"e^{ln(A) - \varepsilon} < f(x) < e^{ln(A) + \varepsilon}").move_to(p3[1].get_center())
        t1=Text("条件：",font_size=34,color=ORANGE)
        t2=Text("待证：",font_size=34,color=ORANGE)

        self.play(Write(p2))
        self.wait(0.5)
        self.play(Transform(p2[1], c1))
        self.play(p2.animate.scale(0.8).to_edge(UP))
        rect1=SurroundingRectangle(p2, color=YELLOW)
        self.play(Create(rect1))
        self.wait()
        self.play(Write(p3))
        self.play(Transform(p3[1], c2))
        self.play(p3.animate.scale(0.8).to_edge(DOWN))
        rect2=SurroundingRectangle(p3, color=BLUE)
        self.play(Create(rect2))
        self.wait(0.5)
        t1.next_to(p2, direction=LEFT)
        t2.next_to(p3, direction=LEFT)
        self.play(FadeIn(t1), FadeIn(t2))
        self.wait()
        self.play(p2.animate.set_opacity(0.4),p3.animate.set_opacity(0.4),t1.animate.set_opacity(0.4),
        t2.animate.set_opacity(0.4),rect1.animate.set_stroke(opacity=0.4),rect2.animate.set_stroke(opacity=0.4)
        )

        #process2
        p4=VGroup(
        MathTex(r"e^{ln(A) + \varepsilon} < A + \varepsilon_0"),
        MathTex(r"e^{ln(A) - \varepsilon} > A - \varepsilon_0")
        ).arrange(DOWN,buff=0.1)
        brace=Brace(p4,LEFT)
        p5=VGroup(MathTex(r"\varepsilon_0 > e^{ln(A) + \varepsilon} - A"),
        MathTex(r"\varepsilon_0 > A - e^{ln(A) - \varepsilon}")
        ).arrange(DOWN,buff=0.1)
        p6=VGroup(MathTex(r"\varepsilon_0 > e^{ln(A) + \varepsilon} - A > 0"),
        MathTex(r"\varepsilon_0 > A - e^{ln(A) - \varepsilon} > 0")
        ).arrange(DOWN,buff=0.1)

        self.play(Write(p4),Write(brace))
        self.wait(0.75)
        self.play(Transform(p4,p5),Transform(brace,Brace(p5,LEFT)))
        self.wait(0.75)
        self.play(Transform(p4,p6),Transform(brace,Brace(p6,LEFT)))
        self.wait()
        self.play(p4.animate.shift(UP*1.5),brace.animate.shift(UP*1.5))
        self.wait()

        #process3
        p7=VGroup(MathTex(r"\exists \delta_1 \text{ s.t. } \varepsilon_0 > e^{ln(A) + \varepsilon} - A > 0"),
        MathTex(r"\exists \delta_2 \text{ s.t. } \varepsilon_0 > A - e^{ln(A) - \varepsilon} > 0")
        ).shift(DOWN).arrange(DOWN,buff=0.1)
        d3=MathTex(r"\delta = min\left\{ \delta_1 , \delta_2\right\}").next_to(p7,DOWN)
        broad_rect1=rect1.copy()
        broad_rect2=rect2.copy()
        broad_rect1.set_stroke(opacity=1)
        broad_rect2.set_stroke(opacity=1)

        self.play(Create(broad_rect1))
        self.wait()
        self.play(Write(p7))
        self.play(Uncreate(broad_rect1))
        self.wait()
        self.play(Write(d3))
        self.wait()
        self.play(Create(broad_rect2))
        self.wait()
        self.clear()

        equal=MathTex(r"\lim_{x \to x_0} ln(f(x)) = ln(\lim_{x \to x_0} f(x))").scale(0.8).set_color(YELLOW).to_corner(UL)
        rect3=SurroundingRectangle(equal,color=BLUE)
        # LHS
        e1 = VGroup(
        MathTex(r"\lim_{x \to x_0}[f(x)^{g(x)}]"),
        MathTex(r"\lim_{x \to x_0}e^{g(x)ln(f(x))}"),
        MathTex(r"e^{\lim_{x \to x_0}[g(x)ln(f(x))]}"),
        MathTex(r"e^{\lim_{x \to x_0}g(x)\lim_{x \to x_0}ln(f(x))}")
        ).shift(UP*0.5)
        #RHS
        e2=VGroup(
        MathTex(r"[\lim_{x \to x_0}f(x)]^{\lim_{x \to x_0}g(x)}"),
        MathTex(r"e^{\lim_{x \to x_0}g(x)ln(\lim_{x \to x_0}f(x))}")
        ).shift(DOWN*3)
        arrow=Arrow(e1[0].get_bottom(),e2[0].get_top(),color=YELLOW)
        self.play(Write(equal),Write(rect3))
        self.play(Write(e1[0]))
        self.wait()
        self.play(Write(arrow),Write(e2[0]))
        self.wait(2)
        self.play(Transform(e1[0], e1[1]),Transform(e2[0], e2[1]))
        self.wait(1)
        self.play(Transform(e1[0], e1[2]))
        self.wait(1)
        self.play(Transform(e1[0], e1[3]))
        self.wait(2)
        self.clear()

        #correct_answer
        formula = [
            r"\lim_{x \to +\infty} x[\frac{1}{e} - (\frac{x}{1 + x})^x]",
            r"\lim_{x \to +\infty} x[\frac{1}{e} - e^{xln(1 + \frac{-1}{1 + x})}]",
            r"\lim_{x \to +\infty} x\left\{\frac{1}{e} - e^{x[\frac{-1}{x + 1} - \frac{1}{2}(\frac{-1}{x + 1})^2 + o(x^{-3})]}\right\}",
            r"\lim_{x \to +\infty} x[\frac{1}{e} - e^{\frac{-x}{x + 1} - \frac{x}{2}(\frac{-1}{x + 1})^2 + o(x^{-2})}]",
            r"\lim_{x \to +\infty} \frac{x}{e}[1 - e^{\frac{1}{x + 1} - \frac{x}{2}(\frac{1}{x + 1})^2 + o(x^{-2})}]",
            r"\lim_{x \to +\infty} \frac{1}{x + 1} - \frac{x}{2}(\frac{1}{x + 1})^2 + o(x^{-2}) = 0",
            r"\lim_{x \to +\infty} \frac{x}{e}\left[1 - \left(1 + \frac{1}{x + 1} - \frac{x}{2}\left(\frac{1}{x + 1}\right)^2 + o(x^{-2})\right)\right]",
            r"\lim_{x \to +\infty} \frac{x}{e}(-\frac{1}{x + 1} + \frac{x}{2}(\frac{1}{x + 1})^2 + o(x^{-2})",
            r"\lim_{x \to +\infty} \frac{1}{e}(-\frac{x}{x + 1} + \frac{x^2}{2}(\frac{1}{x + 1})^2 + o(x^{-1}) = \frac{1}{-2e}"
        ]
        a2 = MathTex(
            r"ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} + \cdots + (-1)^{n+1}\frac{x^n}{n} + \cdots").set_color(
            BLUE).to_edge(DOWN)
        a3 = MathTex(r"e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots + \frac{x^n}{n!} + \cdots").set_color(
            BLUE).to_edge(DOWN)

        current_formula = MathTex(formula[0]).scale(1.15).set_color(ORANGE).shift(UP)
        self.play(Write(current_formula))
        self.wait()
        current_rects = []
        current_a = None
        for i in range(len(formula) - 1):
            if current_rects:
                self.play(*[FadeOut(rect) for rect in current_rects])
                current_rects = []
            if i == 0:
                next_formula_obj = MathTex(formula[1]).scale(1.15).set_color(ORANGE).shift(UP)
                next_formula_obj.move_to(current_formula.get_center())
                target_part = next_formula_obj[0][18:26]  # 选择 xln(1 + \frac{-1}{1 + x}) 部分
                rect = SurroundingRectangle(target_part, buff=0.05, color=RED, stroke_width=2)
                current_rects.append(rect)
                self.play(
                    ReplacementTransform(current_formula, next_formula_obj),
                    FadeIn(a2, shift=UP),
                    Create(rect)
                )
                current_formula = next_formula_obj
                current_a = a2
                self.wait()
                continue

            elif i == 3:
                next_formula_obj = MathTex(formula[4]).scale(1.15).set_color(ORANGE).shift(UP)
                next_formula_obj.move_to(current_formula.get_center())
                target_part = next_formula_obj[0][
                              16:40]  #选择\frac{1}{x + 1} - \frac{x}{2}(\frac{1}{x + 1})^2 + o(x^{-2})部分
                rect = SurroundingRectangle(target_part, buff=0.05, color=RED, stroke_width=2)
                current_rects.append(rect)

                #移除之前的辅助公式a2，显示a3
                if current_a:
                    self.play(FadeOut(current_a))

                self.play(
                    ReplacementTransform(current_formula, next_formula_obj),
                    FadeIn(a3, shift=UP),
                    Create(rect)
                )
                current_formula = next_formula_obj
                current_a = a3
                self.wait()
                continue

            elif i == 5:
                next_formula_obj = MathTex(formula[6]).scale(1.15).set_color(ORANGE).shift(UP)
                next_formula_obj.move_to(current_formula.get_center())

                # 只框选一次项 \frac{1}{x + 1}
                part1 = next_formula_obj[0][16:21]
                rect1 = SurroundingRectangle(part1, buff=0.03, color=RED, stroke_width=2)

                current_rects.append(rect1)

                self.play(
                    ReplacementTransform(current_formula, next_formula_obj),
                    Create(rect1)
                )
                current_formula = next_formula_obj
                self.wait(2.5)
                continue
            next_formula_obj = MathTex(formula[i + 1]).scale(1.15).set_color(ORANGE).shift(UP)
            next_formula_obj.move_to(current_formula.get_center())
            self.play(ReplacementTransform(current_formula, next_formula_obj))
            current_formula = next_formula_obj
            self.wait(1)
        self.wait(2)
        # 清理所有元素
        to_fade_out = [current_formula]
        if current_a:
            to_fade_out.append(current_a)
        if current_rects:
            to_fade_out.extend(current_rects)
        self.play(*[FadeOut(obj) for obj in to_fade_out])
        self.wait()

        #extend
        f1=MathTex(r"e^x = e^{-1} + e^{-1}(x-1) + e^{-1}\frac{(x-1)^2}{2!} + e^{-1}\frac{(x-1)^3}{3!} + \cdots + e^{-1}\frac{(x-1)^n}{n!} + \cdots").scale(0.8).set_color(YELLOW)
        f2=MathTex(r"\lim_{x \to \pi} \frac{sin(3x)}{tan(5x)} = ?").scale(1.1).set_color(GREEN)
        self.play(Write(f1))
        self.wait()
        self.play(FadeOut(f1))
        self.wait()
        self.play(Write(f2))
        self.wait()
        self.play(FadeOut(f2))
        self.wait()
