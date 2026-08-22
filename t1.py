from manim import *
import numpy as np
#manim -pql t1.py Test
def create_grid(
     rows,
    cols,
    cell_size=0.7,
    origin=ORIGIN,
    show_edge_labels=True,
    label_color=WHITE,
    label_font_size=20,
    **kwargs
):
    grid_group = VGroup()
    cells = [[None for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            square = Square(
                side_length=cell_size,
                stroke_color=kwargs.get("stroke_color", GREY),
                stroke_width=kwargs.get("stroke_width", 1),
                fill_color=kwargs.get("fill_color", "#1E1E1E"),
                fill_opacity=kwargs.get("fill_opacity", 0.8),
            )
            square.move_to(origin + np.array([j * cell_size, -i * cell_size, 0]))
            grid_group.add(square)
            cells[i][j] = square

    col_labels = VGroup()
    row_labels = VGroup()

    if show_edge_labels:
        # 列标签：放置在每列上方
        for j in range(cols):
            label = MathTex(str(j), font_size=label_font_size, color=label_color)
            # 位于第 j 列中心上方，距顶边一点距离
            label.move_to(origin + np.array([j * cell_size, cell_size / 2 + 0.15, 0]))
            col_labels.add(label)

        # 行标签：放置在每行左侧
        for i in range(rows):
            label = MathTex(str(i), font_size=label_font_size, color=label_color)
            label.move_to(origin + np.array([-cell_size / 2 - 0.15, -i * cell_size, 0]))
            row_labels.add(label)

    return grid_group, cells, col_labels, row_labels

def label_cell(cell, text, color=WHITE, font_size=20):
    label = MathTex(text, font_size=font_size, color=color)
    label.move_to(cell.get_center())
    return label

def draw_arrow_between_cells(self, start_cell, end_cell, cell_size,
                             color=YELLOW, stroke_width=5, tip_length=0.2,
                             extra_gap=0.05):
    start_center = start_cell.get_center()
    end_center = end_cell.get_center()
    buff = cell_size / 2 + extra_gap
    arrow = Arrow(
        start=start_center,
        end=end_center,
        buff=buff,
        stroke_width=stroke_width,
        tip_length=tip_length,
        color=color,
    )
    return arrow

def create_legend(self):
    # 两个小方形
    p_square = Square(side_length=0.4, fill_color=GOLD, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
    n_square = Square(side_length=0.4, fill_color=BLUE, fill_opacity=1, stroke_width=1, stroke_color=WHITE)

    # 文字标签
    p_label = Text("P态(必输态)", font="SimHei", font_size=24, color=WHITE)
    n_label = Text("N态(必胜态)", font="SimHei", font_size=24, color=WHITE)

    # 组合成行
    p_legend = VGroup(p_square, p_label).arrange(RIGHT, buff=0.2)
    n_legend = VGroup(n_square, n_label).arrange(RIGHT, buff=0.2)
    legend = VGroup(p_legend, n_legend).arrange(LEFT, buff=5, aligned_edge=UP)

    legend.to_edge(UP , buff=0.5)

    return legend

def draw_diagonal_line(self, cells, d, color=GOLD, stroke_width=2, dashed=True, **kwargs):
    rows = len(cells)
    cols = len(cells[0]) if rows > 0 else 0
    points = []
    for row in range(rows):
        col = row + d
        if 0 <= col < cols:
            points.append(cells[row][col].get_center())

    if len(points) < 2:
        return None
    line_class = DashedLine if dashed else Line
    line = line_class(
        points[0],
        points[-1],
        color=color,
        stroke_width=stroke_width,
        **kwargs
    )
    return line
class Test(MovingCameraScene):
    def construct(self):
        default_stroke_color = GREY
        default_stroke_width = 1  

        self.main_group = VGroup()
        grid, cells, col_labels, row_labels = create_grid(rows=12, cols=23, cell_size=0.55, origin=np.array([-5.5,2.4,0]),show_edge_labels=True, label_color=WHITE, label_font_size=18)
        self.main_group.add(grid, col_labels, row_labels)
        self.play(Create(grid))
        self.play(
            LaggedStart(*[Create(label) for label in col_labels], lag_ratio=0.1),
            LaggedStart(*[Create(label) for label in row_labels], lag_ratio=0.1),
            run_time=2
        )
        self.wait(1)

        self.play(cells[5][9].animate.set_stroke(RED, width=4))
        self.wait(1)

        arrow = draw_arrow_between_cells(self, cells[5][9], cells[5][3], cell_size=0.7,color=YELLOW)
        self.play(AnimationGroup(
            cells[5][3].animate.set_stroke(RED, width=4),
            Create(arrow)
        ))
        self.wait()

        self.play(AnimationGroup(
            cells[5][3].animate.set_stroke(default_stroke_color, width=default_stroke_width),
            FadeOut(arrow)
        ))

        arrow = draw_arrow_between_cells(self, cells[5][9], cells[1][9], cell_size=0.7,color=YELLOW)
        self.play(AnimationGroup(
            cells[1][9].animate.set_stroke(RED, width=4),
            Create(arrow)
        ))
        self.wait()

        self.play(AnimationGroup(
            cells[1][9].animate.set_stroke(default_stroke_color, width=default_stroke_width),
            FadeOut(arrow)
        ))

        arrow = draw_arrow_between_cells(self, cells[5][9], cells[2][6], cell_size=0.7,color=YELLOW)
        self.play(AnimationGroup(
            cells[2][6].animate.set_stroke(RED, width=4),
            Create(arrow)
        ))
        self.wait()

        self.play(AnimationGroup(
            cells[5][9].animate.set_stroke(default_stroke_color, width=default_stroke_width),
            cells[2][6].animate.set_stroke(default_stroke_color, width=default_stroke_width),
            FadeOut(arrow)
        ))
        legend = create_legend(self)
        self.main_group.add(legend)
        tex = label_cell(cells[3][5], "(3,5)")
        self.main_group.add(tex)
        self.play(AnimationGroup(
            cells[3][5].animate.set_color(GOLD),
            FadeIn(tex),FadeIn(legend)
        ))
        self.wait()

        anims = [cells[i][5].animate.set_color(BLUE) for i in range(12) if i != 3]
        self.play(AnimationGroup(*anims, lag_ratio=0.15), run_time=2)
        self.wait()
        anims = [cells[3][i].animate.set_color(BLUE) for i in range(23) if i != 5]
        self.play(AnimationGroup(*anims, lag_ratio=0.15), run_time=2)
        self.wait()
        anims = [cells[i][2+i].animate.set_color(BLUE) for i in range(12) if i != 3]
        self.play(AnimationGroup(*anims, lag_ratio=0.15), run_time=2)
        self.wait()
        arrow = draw_arrow_between_cells(self, cells[3][9], cells[3][5], cell_size=0.7,color=YELLOW)
        self.play(AnimationGroup(
            cells[3][9].animate.set_color(GOLD),
            Create(arrow)
        ))
        self.wait()
        mid = (arrow.get_start() + arrow.get_end()) / 2
        size = 0.15
        line1 = Line(mid + np.array([-size, -size, 0]), mid + np.array([size, size, 0]),
                     color=RED, stroke_width=5)
        line2 = Line(mid + np.array([-size, size, 0]), mid + np.array([size, -size, 0]),
                     color=RED, stroke_width=5)
        cross = VGroup(line1, line2)

        self.play(Create(cross))
        self.wait()

        self.play(AnimationGroup(FadeOut(arrow), FadeOut(cross),
            cells[3][9].animate.set_color(BLUE)
        ))
        self.wait()
        anims = []
        for i in range(12):
            for j in range(23):
                if (i == 0 and j == 0) or (i == 1 and j == 2) or (i == 2 and j == 1) or (i == 3 and j == 5) or (i == 5 and j == 3):
                    anims.append(cells[i][j].animate.set_color(GOLD))
                    tex = label_cell(cells[i][j], f"({i},{j})")
                    tex.set_z_index(10)
                    self.main_group.add(tex)
                    anims.append(FadeIn(tex))
                elif (i<=5 and i!=4) or (j<=5 and j!=4) or (abs(i-j)<=2):
                    anims.append(cells[i][j].animate.set_color(BLUE))
        self.play(AnimationGroup(*anims, lag_ratio=0.15), run_time=2)
        self.wait()
        self.play(AnimationGroup(
            cells[4][7].animate.set_stroke(RED, width=5),
            cells[7][4].animate.set_stroke(RED, width=5)
        ))
        self.wait()
        self.play(AnimationGroup(
            cells[4][7].animate.set_stroke(default_stroke_color, width=default_stroke_width),
            cells[7][4].animate.set_stroke(default_stroke_color, width=default_stroke_width),
        ))
        l1 = label_cell(cells[4][7], "(4,7)").set_z_index(10)
        l2 = label_cell(cells[7][4], "(7,4)")
        self.play(AnimationGroup(
            cells[7][4].animate.set_color(GOLD),
            cells[4][7].animate.set_color(GOLD),
            FadeIn(l1),
            FadeIn(l2)
        ))
        self.main_group.add(l1)
        self.main_group.add(l2)
        self.wait()

        all_lines = VGroup()
        for d in range(4):
            line = draw_diagonal_line(self, cells, d, color=RED, dashed=True, stroke_width=3)
            if line:
                line.set_z_index(10)
                all_lines.add(line)
                self.main_group.add(line)
         
        self.play(LaggedStart(*[Create(l) for l in all_lines], lag_ratio=0.2), run_time=3)
        self.wait(2)
        anims = [cells[0][0].animate.set_stroke(YELLOW, width=5),
                cells[1][2].animate.set_stroke(YELLOW, width=5),
                cells[3][5].animate.set_stroke(YELLOW, width=5),
                cells[4][7].animate.set_stroke(YELLOW, width=5),
                ]
        self.play(AnimationGroup(*anims, lag_ratio=0.5), run_time=2)
        self.wait()
        anims = [cells[0][0].animate.set_stroke(default_stroke_color, width=default_stroke_width),
                cells[1][2].animate.set_stroke(default_stroke_color, width=default_stroke_width),
                cells[3][5].animate.set_stroke(default_stroke_color, width=default_stroke_width),
                cells[4][7].animate.set_stroke(default_stroke_color, width=default_stroke_width),
                ]
        self.play(AnimationGroup(*anims, lag_ratio=0))
        self.wait()
        anims = []
        for i in range(12):
            for j in range(23):
                if j-i==3 and i<4:
                    anims.append(cells[i][j].animate.set_stroke(GREEN, width=5))
        self.play(AnimationGroup(*anims, lag_ratio=0.05), run_time=2)
        self.wait()
        anims = []
        for i in range(12):
            for j in range(23):
                if j-i==3 and i>4:
                    anims.append(cells[i][j].animate.set_stroke(YELLOW, width=5))
        self.bring_to_front(all_lines)
        self.play(AnimationGroup(*anims, lag_ratio=0.05), run_time=2)
        self.wait()
        for i in range(12):
            for j in range(23):
                if j-i==3 and i!=4:
                    anims.append(cells[i][j].animate.set_stroke(default_stroke_color, width=default_stroke_width))
        self.play(AnimationGroup(*anims, lag_ratio=0), run_time=2)
        self.wait()

        self.play(self.main_group.animate.scale(0.675).to_edge(LEFT, buff=0.3))
        self.wait()
        # 已有代码：显示 mex_formula 和 diff_formula
                # --- 前面三行公式（保持不变） ---
        mex_formula = MathTex(
            r"\operatorname{mex}(S) = \min(\mathbb{N} \setminus S)",
            font_size=36, color=WHITE
        )
        diff_formula = MathTex(
            r"D(d) = (m_d, m_d + d),",
            font_size=36, color=WHITE
        )
        diff_formula1 = MathTex(
            r"m_d = \operatorname{mex}(S)",
            font_size=36, color=WHITE
        )
        formulas = VGroup(mex_formula, diff_formula, diff_formula1).arrange(
            DOWN, buff=0.8, aligned_edge=LEFT
        )
        formulas.to_edge(RIGHT, buff=0.6)
        self.play(Write(formulas))
        self.wait(2)

        # 矩形圈住 mex
        rect = SurroundingRectangle(mex_formula, color=YELLOW, buff=0.15)
        self.play(Create(rect))
        self.wait(1)
        self.play(FadeOut(formulas), FadeOut(rect))
        self.wait(0.5)

        # --- 创建与前面三行对齐的布局模板 ---
        # 先构建最终三行（仅用于获取坐标，不加入场景）
        s_final_template = MathTex(r"S = \{0,1,2,3,5\}", font_size=36, color=WHITE)
        e2_template = MathTex(r"\operatorname{mex}(S) = 4", font_size=36, color=WHITE)
        e3_template = MathTex(r"D(3) = (4, 7)", font_size=36, color=WHITE)
        template_group = VGroup(s_final_template, e2_template, e3_template).arrange(
            DOWN, buff=0.8, aligned_edge=LEFT
        )
        template_group.to_edge(RIGHT, buff=0.6)

        # 获取目标中心坐标
        pos_s = s_final_template.get_center()
        pos_e2 = e2_template.get_center()
        pos_e3 = e3_template.get_center()

        # 显示初始空集合（移动到目标位置）
        s_empty = MathTex(r"S = \{\}", font_size=36, color=WHITE)
        s_empty.move_to(pos_s)
        self.play(Write(s_empty))
        self.wait(0.5)

        # 辅助函数：更新集合，保持位置不变
        def update_set(new_str, old_mob):
            new_mob = MathTex(new_str, font_size=36, color=WHITE)
            new_mob.move_to(old_mob.get_center())  # 或直接 move_to(pos_s)
            self.play(ReplacementTransform(old_mob, new_mob))
            self.wait(0.5)
            return new_mob

        # 依次圈出 P 态并更新集合
        rect0 = SurroundingRectangle(cells[0][0], color=YELLOW, buff=0.05)
        self.play(Create(rect0))
        self.wait(0.5)
        current_set = update_set(r"S = \{0\}", s_empty)
        self.wait(1)
        self.play(FadeOut(rect0))

        rect1 = SurroundingRectangle(cells[1][2], color=YELLOW, buff=0.05)
        self.play(Create(rect1))
        self.wait(0.5)
        current_set = update_set(r"S = \{0,1,2\}", current_set)
        self.wait(1)
        self.play(FadeOut(rect1))

        rect3 = SurroundingRectangle(cells[3][5], color=YELLOW, buff=0.05)
        self.play(Create(rect3))
        self.wait(0.5)
        current_set = update_set(r"S = \{0,1,2,3,5\}", current_set)
        self.wait(1)
        self.play(FadeOut(rect3))

        # 显示 e2 和 e3，位置已经对齐
        e2 = MathTex(r"\operatorname{mex}(S) = 4", font_size=36, color=WHITE).move_to(pos_e2)
        e3 = MathTex(r"D(3) = (4, 7)", font_size=36, color=WHITE).move_to(pos_e3)
        self.play(Write(e2))
        self.wait(0.8)
        self.play(Write(e3))
        self.wait(2)

        self.play(FadeOut(current_set), FadeOut(e2), FadeOut(e3))
        self.play(FadeIn(formulas))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
#manim -pql t1.py Test2

CANDY_BODY_COLOR = "#FF69B4"
CANDY_HIGHLIGHT_COLOR = WHITE
CANDY_STROKE_COLOR = WHITE
PLAYER_COLOR = WHITE
PLAYER_ACTIVE_COLOR = RED

def create_candy(radius=0.2):
    """创建单个糖果：圆形身体 + 高光点"""
    body = Circle(
        radius=radius,
        fill_color=CANDY_BODY_COLOR,
        fill_opacity=1,
        stroke_color=CANDY_STROKE_COLOR,
        stroke_width=1.5,
    )
    highlight = Dot(
        radius=radius * 0.35,
        color=CANDY_HIGHLIGHT_COLOR,
    ).move_to(body.get_center() + UP * radius * 0.4 + LEFT * radius * 0.4)
    return VGroup(body, highlight)

def create_pile(n, center=ORIGIN, seed=42):
    """
    将 n 个糖果自然堆成一堆（金字塔式，带随机偏移）。
    返回 VGroup，包含所有糖果。
    """
    np.random.seed(seed)
    pile = VGroup()

    rows = []
    remaining = n
    row_size = 1
    while remaining > 0:
        count = min(row_size, remaining)
        rows.append(count)
        remaining -= count
        row_size += 1

    x_step = 0.45   # 水平间距
    y_step = 0.45   # 垂直间距

    for row_idx, count in enumerate(rows):
        for col_idx in range(count):
            x = (col_idx - (count - 1) / 2) * x_step
            y = -row_idx * y_step
            x += np.random.uniform(-0.06, 0.06)
            y += np.random.uniform(-0.06, 0.06)

            candy = create_candy()
            candy.move_to(center + np.array([x, y, 0]))
            pile.add(candy)

    return pile

def create_character(color=WHITE, scale=1.0, mood="happy"):
    """
    创建简约卡通角色。
    mood: "happy" 或 "sad"，控制嘴部弧线方向
    """
    # 头部
    head = Circle(
        radius=0.35 * scale,
        color=color,
        fill_color=color,
        fill_opacity=0.1,
        stroke_width=3 * scale,
    )

    # 根据 mood 创建嘴部弧线
    if mood == "happy":
        # 笑脸：上半圆弧
        mouth = Arc(
            radius=0.18 * scale,
            start_angle=0,          # 从正 x 轴开始
            angle=PI,               # 逆时针 180°，得到上半圆
            color=color,
            stroke_width=3 * scale,
        ).move_to(head.get_center() + DOWN * 0.15 * scale)
    elif mood == "sad":
        # 哭脸：下半圆弧
        mouth = Arc(
            radius=0.18 * scale,
            start_angle=PI,         # 从负 x 轴开始
            angle=PI,               # 逆时针 180°，得到下半圆
            color=color,
            stroke_width=3 * scale,
        ).move_to(head.get_center() + DOWN * 0.15 * scale)
    else:
        raise ValueError("mood must be 'happy' or 'sad'")

    # 眼睛
    eye1 = Dot(
        radius=0.04 * scale,
        color=color,
    ).move_to(head.get_center() + UP * 0.12 * scale + LEFT * 0.15 * scale)
    eye2 = Dot(
        radius=0.04 * scale,
        color=color,
    ).move_to(head.get_center() + UP * 0.12 * scale + RIGHT * 0.15 * scale)

    # 身体（椭圆）
    body = Ellipse(
        width=0.7 * scale,
        height=0.8 * scale,
        color=color,
        stroke_width=3 * scale,
        fill_color=color,
        fill_opacity=0.1,
    ).move_to(head.get_center() + DOWN * 0.8 * scale)

    return VGroup(head, mouth, eye1, eye2, body)

def set_character_color(character, color):
    """
    修改角色颜色，但眼睛（Dot）保持不变。
    """
    for mob in character:
        if isinstance(mob, Dot):
            # 眼睛保持白色，不改变
            continue
        elif isinstance(mob, Circle):
            mob.set_stroke(color)
            mob.set_fill(color, opacity=0.1)
        elif isinstance(mob, Ellipse):
            mob.set_stroke(color)
            mob.set_fill(color, opacity=0.1)
        elif isinstance(mob, Arc):
            mob.set_stroke(color)

class Test2(Scene):
    def construct(self):
        self.state_label = None
        self.camera.background_color = "#0E1116"

        # 颜色常量
        self.player_default_color = PLAYER_COLOR
        self.player_left_color = RED
        self.player_right_color = BLUE

        # 位置参数
        self.left_pile_center = LEFT * 1.5 + UP * 0.3
        self.right_pile_center = RIGHT * 1.5 + UP * 0.3
        self.player1_position = LEFT * 3 + DOWN * 2.5
        self.player2_position = RIGHT * 3 + DOWN * 2.5

        # 创建两个角色
        player1 = create_character(color=self.player_default_color, scale=0.9, mood="sad")
        player1.move_to(self.player1_position)
        player2 = create_character(color=self.player_default_color, scale=0.9, mood="happy")
        player2.move_to(self.player2_position)

        self.player1 = player1
        self.player2 = player2

        # ========== 第一部分：基础取球演示（人物不变色） ==========
        left_pile = create_pile(4, center=self.left_pile_center, seed=42)
        right_pile = create_pile(7, center=self.right_pile_center, seed=7)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(1)
        self.play(FadeIn(player1), FadeIn(player2))
        self.wait(1)

        # 动画1：左边拿两个球
        candies_left = list(left_pile[-2:])  # 取最后两个（视觉上方）
        directions_left = ["left", "left"]
        self.move_candies_and_restore(candies_left, directions_left)
        self.wait(1)

        # 动画2：右边拿三个球
        candies_right = list(right_pile[-3:])
        directions_right = ["right", "right", "right"]
        self.move_candies_and_restore(candies_right, directions_right)
        self.wait(1)

        # 动画3：左右同时拿两个球
        candies_left_3 = list(left_pile[-2:])
        candies_right_3 = list(right_pile[-2:])
        candies = candies_left_3 + candies_right_3
        directions = ["left", "left", "right", "right"]
        self.move_candies_and_restore(candies, directions)
        self.wait(1)

        self.play(FadeOut(left_pile), FadeOut(right_pile))
        self.wait(0.5)

        # ========== 第二部分：四个回合的 (1,2) 必败演示 ==========
        self.play_round(player1, player2, 1)
        self.wait(1)
        self.play_round(player1, player2, 2)
        self.wait(1)
        self.play_round(player1, player2, 3)
        self.wait(1)
        self.play_round(player1, player2, 4)
        self.wait(1)

        # ========== 第二部分与第三部分之间：介绍 P 态与 N 态 ==========
        self.introduce_pn_states(player1, player2)
        self.wait(1)

                # ========== 第三部分：展示五个局面 ==========
        states = [(4,4), (3,5), (2,6), (1,7), (0,8)]

        # 创建并显示第一个局面
        left_pile = create_pile(states[0][0], center=self.left_pile_center, seed=100)
        right_pile = create_pile(states[0][1], center=self.right_pile_center, seed=200)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(0.5)

        # 依次过渡到后面的局面
        for idx in range(1, len(states)):
            left_n, right_n = states[idx]
            left_pile, right_pile = self.transition_state(
                left_pile, right_pile, left_n, right_n, idx
            )
            self.wait(0.5)

                # ========== 续写：回到 (2,6) 局面 ==========
        # 当前画面是 (0,8)，先清空，再创建 (2,6)
        if len(left_pile) > 0 or len(right_pile) > 0:
            self.play(FadeOut(left_pile), FadeOut(right_pile))
            self.wait(0.5)

        left_pile = create_pile(2, center=self.left_pile_center, seed=300)
        right_pile = create_pile(6, center=self.right_pile_center, seed=301)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(1)

        # 从右边拿走 5 个糖果，变成 (2,1)
        right_five = list(right_pile[-5:])

        # 左边角色标红，表示先手操作
        set_character_color(player1, self.player_left_color)
        self.remove_candies(right_five, ["right"] * 5, fly_time=0.6)
        set_character_color(player1, self.player_default_color)

        # 手动从 right_pile 中移除，确保后续 FadeOut 不包含已移除糖果
        for candy in right_five:
            if candy in right_pile:
                right_pile.remove(candy)

        self.wait(1)

        # 清理 (2,1) 局面
        if len(left_pile) > 0 or len(right_pile) > 0:
            self.play(FadeOut(left_pile), FadeOut(right_pile))
            self.wait(0.5)

        # ========== 续写：快速演示三个局面变化 ==========
        quick_demos = [
            # (左边初始数, 右边初始数, 左边取走数, 右边取走数)
            (0, 8, 0, 8),   # (0,8) -> (0,0)
            (1, 7, 0, 5),   # (1,7) -> (1,2)
            (4, 4, 4, 4),   # (4,4) -> (0,0)
        ]

        for i, (left_n, right_n, take_left, take_right) in enumerate(quick_demos):
            left_pile = create_pile(left_n, center=self.left_pile_center, seed=500 + i * 2)
            right_pile = create_pile(right_n, center=self.right_pile_center, seed=501 + i * 2)

            self.play(FadeIn(left_pile), FadeIn(right_pile))
            self.wait(1)

            take_candies = []
            take_dirs = []

            if take_left > 0:
                take_candies.extend(list(left_pile[-take_left:]))
                take_dirs.extend(["left"] * take_left)

            if take_right > 0:
                take_candies.extend(list(right_pile[-take_right:]))
                take_dirs.extend(["right"] * take_right)

            # 左边角色标红，表示先手操作
            set_character_color(player1, self.player_left_color)
            self.remove_candies(take_candies, take_dirs, fly_time=0.35)
            set_character_color(player1, self.player_default_color)

            for candy in take_candies:
                if candy in left_pile:
                    left_pile.remove(candy)
                if candy in right_pile:
                    right_pile.remove(candy)

            self.wait(1)

            if len(left_pile) > 0 or len(right_pile) > 0:
                self.play(FadeOut(left_pile), FadeOut(right_pile))

        self.show_property_1()

        self.demonstrate_p_state_successors()

        # ========== 总结递推性质 2 ==========
        self.show_property_2()

    def move_candies_and_restore(self, candies, directions, fly_time=0.6, restore_time=0.6):
        """移动糖果飞出屏幕再恢复原位，用于基础演示"""
        original_positions = [candy.get_center() for candy in candies]
        targets = []
        for candy, direction in zip(candies, directions):
            if direction == "left":
                target = np.array([-config.frame_width / 2 - 1, candy.get_center()[1], 0])
            else:
                target = np.array([config.frame_width / 2 + 1, candy.get_center()[1], 0])
            targets.append(target)

        self.play(
            *[candy.animate.move_to(target) for candy, target in zip(candies, targets)],
            run_time=fly_time
        )
        self.wait(0.5)
        self.play(
            *[candy.animate.move_to(pos) for candy, pos in zip(candies, original_positions)],
            run_time=restore_time
        )

    def play_round(self, player1, player2, round_num):
        """演示一个回合，从 (1,2) 开始"""
        # 创建本回合的糖果堆
        left_pile = create_pile(1, center=self.left_pile_center, seed=42 + round_num)
        right_pile = create_pile(2, center=self.right_pile_center, seed=7 + round_num)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(1)

        # 先手动作
        if round_num == 1:
            first_candies = [left_pile[0]]
            first_directions = ["left"]
            first_pile = left_pile
        elif round_num == 2:
            first_candies = [right_pile[0]]
            first_directions = ["right"]
            first_pile = right_pile
        elif round_num == 3:
            first_candies = [right_pile[0], right_pile[1]]
            first_directions = ["right", "right"]
            first_pile = right_pile
        elif round_num == 4:
            first_candies = [left_pile[0], right_pile[0]]
            first_directions = ["left", "right"]
            # 这里涉及两个堆，需分别处理移除
            first_pile = None

        set_character_color(player1, self.player_left_color)
        self.remove_candies(first_candies, first_directions)
        set_character_color(player1, self.player_default_color)
        self.wait(0.5)

        # 从堆中移除先手取走的糖果，确保后手不会重复选择
        if first_pile is not None:
            for candy in first_candies:
                if candy in first_pile:
                    first_pile.remove(candy)
        else:  # round 4 涉及两个堆
            if left_pile[0] in first_candies:
                left_pile.remove(left_pile[0])
            if right_pile[0] in first_candies:
                right_pile.remove(right_pile[0])

        # 后手动作：取走所有剩余糖果
        remaining_left = list(left_pile)
        remaining_right = list(right_pile)
        second_candies = []
        second_directions = []
        for candy in remaining_left:
            second_candies.append(candy)
            second_directions.append("left")
        for candy in remaining_right:
            second_candies.append(candy)
            second_directions.append("right")

        set_character_color(player2, self.player_right_color)
        self.remove_candies(second_candies, second_directions)
        set_character_color(player2, self.player_default_color)

        # 后手赢，播放庆祝动画（右侧圆锥形彩带）
        self.celebrate_win(player2)

        # 淡出空的糖果堆
        self.play(FadeOut(left_pile), FadeOut(right_pile))

    def remove_candies(self, candies, directions, fly_time=0.6):
        """同时移除多个糖果，飞出屏幕"""
        targets = []
        for candy, direction in zip(candies, directions):
            if direction == "left":
                target = np.array([-config.frame_width / 2 - 1, candy.get_center()[1], 0])
            else:
                target = np.array([config.frame_width / 2 + 1, candy.get_center()[1], 0])
            targets.append(target)

        self.play(
            *[candy.animate.move_to(target) for candy, target in zip(candies, targets)],
            run_time=fly_time
        )
        # 从场景中移除糖果对象
        for candy in candies:
            if candy in self.mobjects:
                self.remove(candy)

    def celebrate_win(self, player, num_streamers=15):
        # 圆锥形礼炮桶（倒三角形，金色）
        barrel = Polygon(
            [-0.25, 0.1, 0],
            [0.25, 0.1, 0],
            [0, -0.4, 0],
            color=GOLD,
            fill_color=GOLD,
            fill_opacity=1,
            stroke_color=WHITE,
            stroke_width=1,
        ).move_to(player.get_center() + RIGHT * 1.0 + DOWN * 0.3)
        muzzle = barrel.get_top()  # 桶口中心

        # 创建彩带（彩色小矩形）
        streamers = VGroup()
        colors = [RED, YELLOW, GREEN, BLUE, PINK, ORANGE, "#00FFFF", "#FFD700"]
        for i in range(num_streamers):
            streamer = Rectangle(
                width=0.08,
                height=0.25,
                fill_color=colors[i % len(colors)],
                fill_opacity=1,
                stroke_width=0,
            ).move_to(muzzle)
            streamer.rotate(np.random.uniform(0, TAU))
            # 喷射方向：向上方圆锥状散开
            angle = -PI / 3 + (i / num_streamers) * (2 * PI / 3)
            distance = np.random.uniform(1.0, 2.0)
            target = muzzle + np.array([np.sin(angle) * distance, np.cos(angle) * distance, 0])
            streamer.target_pos = target
            streamer.target_rotation = np.random.uniform(-PI, PI)
            streamers.add(streamer)

        # 显示礼炮桶
        self.play(FadeIn(barrel))
        self.wait(0.2)

        # 阶段1：彩带喷射（只移动和旋转，不淡出）
        self.play(
            *[s.animate.move_to(s.target_pos).rotate(s.target_rotation) for s in streamers],
            run_time=0.6,
            rate_func=linear,
        )

        # 阶段2：彩带自然下落并逐渐淡出
        # 为每个彩带同时添加下落和淡出动画
        fall_anims = []
        for s in streamers:
            fall_anims.append(AnimationGroup(
                s.animate.shift(DOWN * 1.5),
                FadeOut(s),
                lag_ratio=0,
            ))
        self.play(*fall_anims, run_time=1.0, rate_func=linear)

        # 移除礼炮桶
        self.play(FadeOut(barrel))

    def transition_state(self, old_left_pile, old_right_pile, new_left_n, new_right_n, idx):
        """
        将两堆糖果从旧局面平滑过渡到新局面。
        返回新的两堆糖果。
        """
        new_left_pile = create_pile(new_left_n, center=self.left_pile_center, seed=100 + idx)
        new_right_pile = create_pile(new_right_n, center=self.right_pile_center, seed=200 + idx)

        self.play(
            ReplacementTransform(old_left_pile, new_left_pile),
            ReplacementTransform(old_right_pile, new_right_pile),
            run_time=0.8
        )
        return new_left_pile, new_right_pile

    def introduce_pn_states(self, player1, player2):
        # 创建说明文字
        title = Text("P 态与 N 态", font="SimHei", font_size=40, color=YELLOW)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title))

        # P 态定义（对应左侧哭脸角色）
        p_text = Text(
            "P 态（必败态）",
            font="SimHei",
            font_size=28,
            color=WHITE,
            line_spacing=0.6
        )
        p_text.next_to(player1, UP, buff=0.8)
        # N 态定义（对应右侧笑脸角色）
        n_text = Text(
            "N 态（必胜态）",
            font="SimHei",
            font_size=28,
            color=WHITE,
            line_spacing=0.6
        )
        n_text.next_to(player2, UP, buff=0.8)

        # 高亮左侧角色（哭脸 = P 态）
        self.play(
            FadeIn(p_text),
            player1.animate.set_color(RED)  # 临时变红强调
        )
        self.wait(1)
        self.play(player1.animate.set_color(PLAYER_COLOR))  # 恢复

        # 高亮右侧角色（笑脸 = N 态）
        self.play(
            FadeIn(n_text),
            player2.animate.set_color(BLUE)
        )
        self.wait(1)
        self.play(player2.animate.set_color(PLAYER_COLOR))

        example_text = Text(
            "(1,2) 就是 P 态",
            font="SimHei",
            font_size=28,
            color=YELLOW,
            line_spacing=0.6
        )
        e1 = Text(
                    "假设：双方均选择最优解",
                    font="SimHei",
                    font_size=24,
                    color=BLUE,
                    line_spacing=0.6
                )
        example_text.next_to(title, DOWN, buff=0.5)
        e1.next_to(example_text,DOWN, buff=0.8)
        self.play(FadeIn(example_text))
        self.wait()
        self.play(FadeIn(e1))
        self.wait()

        # 清理文字，保留角色
        self.play(FadeOut(title), FadeOut(p_text), FadeOut(n_text), FadeOut(example_text),FadeOut(e1))
    def show_property_1(self):
        """展示递推性质1，同时用 (2,6)->(2,1) 动画辅助说明"""
        # 隐藏两个角色，避免干扰（可选：如果希望保留角色，可以注释掉这两行）
        if hasattr(self, 'player1') and hasattr(self, 'player2'):
            self.play(FadeOut(self.player1), FadeOut(self.player2), run_time=0.5)
            self.wait(0.3)

        # 顶部标题
        title = Text("局面的递推性质 1", font="SimHei", font_size=44, color=YELLOW)
        title.to_edge(UP, buff=0.6)

        # 下方句子：中文 + LaTeX 字母
        text_for = Text("对于", font="SimHei", font_size=36, color=WHITE)
        n_tex = MathTex("N", color=BLUE, font_size=48)
        text_after_n = Text("态的后继局面总存在一个是", font="SimHei", font_size=36, color=WHITE)
        p_tex = MathTex("P", color=RED, font_size=48)
        text_end = Text("态", font="SimHei", font_size=36, color=WHITE)

        sentence = VGroup(text_for, n_tex, text_after_n, p_tex, text_end)
        sentence.arrange(RIGHT, buff=0.25)
        sentence.next_to(title, DOWN, buff=1.0)

        # 先显示文字
        self.play(FadeIn(title), FadeIn(sentence))
        self.wait(0.8)

        # 在文字下方创建 (2,6) 糖果堆
        left_pile = create_pile(2, center=LEFT * 1.5 + DOWN * 2.0, seed=700)
        right_pile = create_pile(6, center=RIGHT * 1.5 + DOWN * 2.0, seed=701)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(0.8)

        # 执行取走右边5个糖果，变成 (2,1)
        right_five = list(right_pile[-5:])
        self.remove_candies(right_five, ["right"] * 5, fly_time=0.6)

        # 从 right_pile 中移除已取走的糖果
        for candy in right_five:
            if candy in right_pile:
                right_pile.remove(candy)

        self.wait(1.2)

        # 可选：淡出所有内容，结束本部分
        self.play(
            FadeOut(title),
            FadeOut(sentence),
            FadeOut(left_pile),
            FadeOut(right_pile),
            run_time=0.8
        )

    def demonstrate_p_state_successors(self):
        """演示 (3,5) 的三个后继局面，并展示后手将其变为 P 态"""
        # 重新显示两个角色（如果之前被隐藏）
        if hasattr(self, 'player1') and hasattr(self, 'player2'):
            self.play(FadeIn(self.player1), FadeIn(self.player2))
            self.wait(0.3)

        # 每个元素为 (先手取左, 先手取右, 后手取左, 后手取右)
        transitions = [
            (2, 0, 0, 3),   # (3,5)->(1,5) -> (1,2)
            (0, 3, 2, 0),   # (3,5)->(3,2) -> (1,2)
            (1, 0, 0, 4),   # (3,5)->(2,5) -> (2,1)
        ]

        for i, (first_left, first_right, second_left, second_right) in enumerate(transitions):
            # 创建 (3,5) 局面
            left_pile = create_pile(3, center=self.left_pile_center, seed=800 + i * 2)
            right_pile = create_pile(5, center=self.right_pile_center, seed=801 + i * 2)
            self.play(FadeIn(left_pile), FadeIn(right_pile))
            self.wait(1)

            # ---- 第一轮：先手取子，变为后继局面 ----
            first_candies = []
            first_dirs = []
            if first_left > 0:
                first_candies.extend(list(left_pile[-first_left:]))
                first_dirs.extend(["left"] * first_left)
            if first_right > 0:
                first_candies.extend(list(right_pile[-first_right:]))
                first_dirs.extend(["right"] * first_right)

            set_character_color(self.player1, self.player_left_color)
            self.remove_candies(first_candies, first_dirs, fly_time=0.4)
            set_character_color(self.player1, self.player_default_color)

            # 从 VGroup 中移除已取走的糖果
            for candy in first_candies:
                if candy in left_pile:
                    left_pile.remove(candy)
                if candy in right_pile:
                    right_pile.remove(candy)

            self.wait(1)

            # ---- 第二轮：后手取子，变为 P 态 ----
            second_candies = []
            second_dirs = []
            if second_left > 0:
                second_candies.extend(list(left_pile[-second_left:]))
                second_dirs.extend(["left"] * second_left)
            if second_right > 0:
                second_candies.extend(list(right_pile[-second_right:]))
                second_dirs.extend(["right"] * second_right)

            set_character_color(self.player2, self.player_right_color)
            self.remove_candies(second_candies, second_dirs, fly_time=0.4)
            set_character_color(self.player2, self.player_default_color)

            # 从 VGroup 中移除已取走的糖果
            for candy in second_candies:
                if candy in left_pile:
                    left_pile.remove(candy)
                if candy in right_pile:
                    right_pile.remove(candy)

            self.wait(1)

            # 淡出当前局面，准备下一个
            if len(left_pile) > 0 or len(right_pile) > 0:
                self.play(FadeOut(left_pile), FadeOut(right_pile))
            self.wait(0.5)  # 每个局面之间额外间隔
    def show_property_2(self):
        """展示递推性质2，并用 (3,5)->(1,5) 动画辅助说明"""
        # 清除当前所有物体，确保画面干净
        if self.mobjects:
            self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8)
            self.wait(0.3)

        # 顶部标题
        title = Text("局面的递推性质 2", font="SimHei", font_size=44, color=YELLOW)
        title.to_edge(UP, buff=0.6)

        # 下方文字：混合中文与 LaTeX 字母
        text_for = Text("对于", font="SimHei", font_size=36, color=WHITE)
        p_tex = MathTex("P", color=RED, font_size=48)
        text_after_p = Text("态的所有后继局面一定为", font="SimHei", font_size=36, color=WHITE)
        n_tex = MathTex("N", color=BLUE, font_size=48)
        text_end = Text("态", font="SimHei", font_size=36, color=WHITE)

        sentence = VGroup(text_for, p_tex, text_after_p, n_tex, text_end)
        sentence.arrange(RIGHT, buff=0.25)
        sentence.next_to(title, DOWN, buff=1.0)

        # 先显示文字
        self.play(FadeIn(title), FadeIn(sentence))
        self.wait(0.8)

        # 在文字下方创建 (3,5) 糖果堆
        left_pile = create_pile(3, center=LEFT * 1.5 + DOWN * 2.0, seed=900)
        right_pile = create_pile(5, center=RIGHT * 1.5 + DOWN * 2.0, seed=901)
        self.play(FadeIn(left_pile), FadeIn(right_pile))
        self.wait(0.8)

        # 取走左边 2 个，变成 (1,5)，展示 P 态的一个后继是 N 态
        left_two = list(left_pile[-2:])
        self.remove_candies(left_two, ["left"] * 2, fly_time=0.6)

        # 从 left_pile 中移除已取走的糖果
        for candy in left_two:
            if candy in left_pile:
                left_pile.remove(candy)

        self.wait(1.2)

        # 淡出所有内容，结束本部分
        self.play(
            FadeOut(title),
            FadeOut(sentence),
            FadeOut(left_pile),
            FadeOut(right_pile),
            run_time=0.8
        )
class Test3(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # 中文 LaTeX 模板
        chinese_template = TexTemplate(
            tex_compiler="xelatex",
            output_format=".xdv",
            preamble=r"\usepackage{ctex}\usepackage{amsmath,amssymb}"
        )

        # ================= 第一部分：证明每个差值都存在对应解 =================
        title1 = Tex(
            r"证明每个差值都存在对应解",
            tex_template=chinese_template,
            font_size=40,
            color=YELLOW
        )
        title1.to_edge(UP, buff=0.4)
        self.play(FadeIn(title1))

        # 归纳奠基
        line1 = Tex(
            r"归纳奠基：\(D(0)=(0,0),\ D(1)=(1,2)\) 均为 P 态",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line1.next_to(title1, DOWN, buff=0.6)
        self.play(Write(line1))
        self.wait(0.8)

        # 归纳递推
        line2 = Tex(
            r"归纳递推 证明：若 \(D(0),\dots,D(k)\) 均为 P 态，则 \(D(k+1)=(m_{k+1}, m_{k+1}+k+1)\) 为 P 态",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line2.next_to(line1, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(line2))
        self.wait(0.8)

        # m 的定义
        line3 = Tex(
            r"其中 \(m_{k+1} = \operatorname{mex}(N \setminus S_k)\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line3.next_to(line2, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(line3))
        self.wait(0.8)

        # 情况 1
        case1_label = Tex(
            r"情况 1",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        case1_formula = self.create_tuple_formula("m_{k+1}", "m_{k+1}+k+1")
        case1_group = VGroup(case1_label, case1_formula).arrange(RIGHT, buff=0.5, aligned_edge=DOWN)
        case1_group.next_to(line3, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(case1_group))
        self.wait(0.5)

        # 圈选 m_{k+1}
        rect1 = SurroundingRectangle(case1_formula[1], color=YELLOW, buff=0.08)
        self.play(Create(rect1))
        self.wait(1)

        # 情况 1 结束，淡出
        self.play(FadeOut(case1_group), FadeOut(rect1))
        self.wait(0.5)

        # 情况 2
        case2_label = Tex(
            r"情况 2",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        case2_formula = self.create_tuple_formula("m_{k+1}", "m_{k+1}+k+1")
        case2_group = VGroup(case2_label, case2_formula).arrange(RIGHT, buff=0.5, aligned_edge=DOWN)
        case2_group.next_to(line3, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(case2_group))
        self.wait(0.5)

        # 圈选 m_{k+1}+k+1
        rect2 = SurroundingRectangle(case2_formula[3], color=YELLOW, buff=0.08)
        self.play(Create(rect2))
        self.wait(1)

        # 隔一秒后显示 d_{k+1} <= k
        self.wait(1)
        d_text2 = MathTex(r"d_{k+1} \le k", font_size=36, color=WHITE)
        d_text2.next_to(case2_group, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(d_text2))
        self.wait(1)

        # 隔一秒后情况 2 内容淡出
        self.wait(1)
        self.play(FadeOut(case2_group), FadeOut(rect2), FadeOut(d_text2))
        self.wait(0.5)

        # 第一部分结论
        conclusion1 = Tex(
            r"\((m_{k+1}, m_{k+1}+k+1)\) 为 P 态，证毕。",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        conclusion1.next_to(line3, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(conclusion1))
        self.wait(2)

        # 淡出第一部分
        self.play(FadeOut(title1), FadeOut(line1), FadeOut(line2), FadeOut(line3), FadeOut(conclusion1))
        self.wait(0.5)

        # ================= 第二部分：证明构造出的解是全部的解 =================
        title2 = Tex(
            r"证明构造出的解是全部的解",
            tex_template=chinese_template,
            font_size=40,
            color=YELLOW
        )
        title2.to_edge(UP, buff=0.4)
        self.play(FadeIn(title2))

        # 假设存在一个解不在构造中
        line4 = Tex(
            r"若存在一个解 \((a,b)\) 不在构造中，即对任意差值 \(d\)，\(D(d) \neq (a,b)\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line4.next_to(title2, DOWN, buff=0.6)
        self.play(Write(line4))
        self.wait(1)

        # 取 d = b - a
        line5 = Tex(
            r"则 \(D(b-a) = (m_{b-a}, m_{b-a}+b-a) \neq (a,b)\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line5.next_to(line4, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(line5))
        self.wait(1)

        # 矛盾，证毕
        line6 = Tex(
            r"矛盾，证毕。",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        line6.next_to(line5, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(line6))
        self.wait(2)

    def create_tuple_formula(self, left_tex, right_tex):
        """
        创建元组形式的公式：(left_tex, right_tex)
        返回包含五个元素的 VGroup: [左括号, 左部分, 逗号, 右部分, 右括号]
        """
        left_paren = MathTex("(", font_size=36, color=WHITE)
        left_part = MathTex(left_tex, font_size=36, color=WHITE)
        comma = MathTex(",", font_size=36, color=WHITE)
        right_part = MathTex(right_tex, font_size=36, color=WHITE)
        right_paren = MathTex(")", font_size=36, color=WHITE)
        formula = VGroup(left_paren, left_part, comma, right_part, right_paren)
        formula.arrange(RIGHT, buff=0.05, aligned_edge=DOWN)  # 底部对齐，紧凑间距
        return formula
class Test4(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # 中文 LaTeX 模板
        chinese_template = TexTemplate(
            tex_compiler="xelatex",
            output_format=".xdv",
            preamble=r"\usepackage{ctex}\usepackage{amsmath,amssymb}"
        )

        title_main = Tex(
            r"Wythoff 博弈",
            tex_template=chinese_template,
            font_size=56,
            color=YELLOW
        )
        title_main.move_to(ORIGIN)
        self.play(Write(title_main))
        self.wait(1.5)
        self.play(FadeOut(title_main))
        self.wait(0.5)

        # ================= 第一部分：D(4) 与 D(4000) =================
        line1 = MathTex(r"D(4) = (6,10)", font_size=48, color=WHITE)
        line1.move_to(UP * 1.5)
        self.play(Write(line1))
        self.wait(1)

        line2 = MathTex(r"D(4000) = ?", font_size=48, color=WHITE)
        line2.next_to(line1, DOWN, buff=1)
        self.play(Write(line2))
        self.wait(1)

        self.play(FadeOut(line1), FadeOut(line2))
        self.wait(0.5)

        # ================= 第二部分：坐标轴与解分布 =================
        axes = Axes(
            x_range=[0, 100, 10],
            y_range=[0, 100, 10],
            x_length=7.5,
            y_length=7.5,
            axis_config={"color": WHITE, "include_numbers": True, "font_size": 18},
            x_axis_config={"label_direction": DOWN},
            y_axis_config={"label_direction": LEFT},
        )
        axes.center()
        self.play(FadeIn(axes))

        phi = (1 + np.sqrt(5)) / 2
        points = []
        n = 0
        while True:
            a = int(np.floor(n * phi))
            b = int(np.floor(n * phi * phi))
            if b > 100:
                break
            if a <= 100 and b <= 100:
                points.append(axes.coords_to_point(a, b))
            n += 1

        dots = VGroup(*[Dot(pt, radius=0.045, color=GOLD) for pt in points])
        self.play(FadeIn(dots), run_time=1.5)

        line_golden = axes.plot(
            lambda x: phi * x,
            x_range=[0, 100 / phi, 1],
            color=YELLOW,
            stroke_width=2.5,
        )
        self.play(Create(line_golden), run_time=2)

        self.wait(1)
        point_on_line = axes.coords_to_point(25, phi * 25)
        label_golden = MathTex(r"y = \varphi x", font_size=40, color=YELLOW)
        label_golden.next_to(point_on_line, UR, buff=0.6)
        phi_expr = MathTex(r"\varphi = \frac{1+\sqrt{5}}{2}", font_size=40, color=WHITE)
        phi_expr.to_corner(RIGHT, buff=0.6)
        self.play(Write(label_golden), Write(phi_expr))
        self.wait(2)

        # ================= 第三部分：通项公式、Beatty条件、数轴 =================
        self.play(
            FadeOut(axes),
            FadeOut(dots),
            FadeOut(line_golden),
            FadeOut(label_golden),
            FadeOut(phi_expr),
        )
        self.wait(0.5)

        formula_D = MathTex(
            r"D(n) = (\lfloor n\varphi \rfloor, \lfloor n\varphi^2 \rfloor)",
            font_size=48,
            color=WHITE
        )
        formula_D.to_edge(UP, buff=0.5)
        self.play(Write(formula_D))
        self.wait(1)

        formula_beatty = MathTex(
            r"\frac{1}{\varphi} + \frac{1}{\varphi^2} = 1",
            font_size=48,
            color=WHITE,
            substrings_to_isolate=[r"\frac{1}{\varphi}", r"\frac{1}{\varphi^2}"]
        )
        formula_beatty.next_to(formula_D, DOWN, buff=0.8)
        self.play(Write(formula_beatty))
        self.wait(1)

        # 取整表达式 → 无取整
        floor_nphi = MathTex(r"\lfloor n\varphi \rfloor", font_size=40, color=WHITE)
        floor_nphi_sq = MathTex(r"\lfloor n\varphi^2 \rfloor", font_size=40, color=WHITE)
        floor_group = VGroup(floor_nphi, floor_nphi_sq).arrange(DOWN, buff=1, aligned_edge=LEFT)
        floor_group.next_to(formula_beatty, DOWN, buff=0.8).to_edge(LEFT, buff=1.5)
        self.play(Write(floor_group))
        self.wait(1)

        nphi = MathTex(r"n\varphi", font_size=40, color=WHITE)
        nphi_sq = MathTex(r"n\varphi^2", font_size=40, color=WHITE)
        no_floor_group = VGroup(nphi, nphi_sq).arrange(DOWN, buff=1, aligned_edge=LEFT)
        no_floor_group.move_to(floor_group.get_center())

        self.play(
            ReplacementTransform(floor_nphi, nphi),
            ReplacementTransform(floor_nphi_sq, nphi_sq),
        )
        self.wait(1)

        # 右侧数轴
        number_line = NumberLine(
            x_range=[0, 4, 0.5],
            length=6,
            color=WHITE,
            include_numbers=False,
            font_size=20,
        ).to_edge(RIGHT, buff=1.2)
        self.play(Create(number_line))

        phi_pos = number_line.n2p(phi)
        phi2_pos = number_line.n2p(2 * phi)

        dot_phi = Dot(phi_pos, color=WHITE, radius=0.08)
        label_phi = MathTex(r"\varphi", font_size=28, color=WHITE).next_to(dot_phi, DOWN, buff=0.1)
        dot_2phi = Dot(phi2_pos, color=WHITE, radius=0.08)
        label_2phi = MathTex(r"2\varphi", font_size=28, color=WHITE).next_to(dot_2phi, DOWN, buff=0.1)

        self.play(FadeIn(dot_phi), FadeIn(label_phi))
        self.wait(0.5)
        self.play(FadeIn(dot_2phi), FadeIn(label_2phi))
        self.wait(0.5)

        distance_line = Line(phi_pos, phi2_pos, color=BLUE, stroke_width=6)
        distance_label = MathTex(r"\varphi", font_size=28, color=BLUE).next_to(distance_line, UP, buff=0.1)
        self.play(Create(distance_line), Write(distance_label))
        self.wait(1)

        # 圈选 Beatty 公式中的两项
        rect_beatty1 = SurroundingRectangle(
            formula_beatty.get_part_by_tex(r"\frac{1}{\varphi}"),
            color=YELLOW,
            buff=0.1
        )
        self.play(Create(rect_beatty1))
        self.wait(1)

        rect_beatty2 = SurroundingRectangle(
            formula_beatty.get_part_by_tex(r"\frac{1}{\varphi^2}"),
            color=YELLOW,
            buff=0.1
        )
        self.play(Create(rect_beatty2))
        self.wait(1)

        # ================= 第四部分：从不等式到组合计数 =================
        leq_formula = MathTex(r"\lfloor n\varphi \rfloor \le N", font_size=40, color=WHITE)
        leq_formula.next_to(number_line, DOWN, buff=0.8)
        self.play(Write(leq_formula))
        self.wait(1)

        less_formula = MathTex(r"n < \frac{N+1}{\varphi}", font_size=40, color=WHITE)
        less_formula.move_to(leq_formula.get_center())
        self.play(ReplacementTransform(leq_formula, less_formula))
        self.wait(1)

        self.play(FadeOut(less_formula))
        self.wait(0.5)

        floor_N1_phi = MathTex(r"\left\lfloor \frac{N+1}{\varphi} \right\rfloor", font_size=40, color=WHITE)
        floor_N1_phi.next_to(nphi, RIGHT, buff=0.8)
        floor_N1_phi2 = MathTex(r"\left\lfloor \frac{N+1}{\varphi^2} \right\rfloor", font_size=40, color=WHITE)
        floor_N1_phi2.next_to(nphi_sq, RIGHT, buff=0.8)

        self.play(Write(floor_N1_phi), Write(floor_N1_phi2))
        self.wait(1)

        self.play(
            FadeOut(number_line),
            FadeOut(dot_phi), FadeOut(label_phi),
            FadeOut(dot_2phi), FadeOut(label_2phi),
            FadeOut(distance_line), FadeOut(distance_label),
        )
        self.wait(1)

        sum_expr = MathTex(
            r"\frac{N+1}{\varphi} + \frac{N+1}{\varphi^2}",
            font_size=48, color=WHITE
        )
        sum_expr.next_to(formula_beatty, DOWN + RIGHT, buff=0.5)
        self.play(Write(sum_expr))
        self.wait(1)

        sum_expr2 = MathTex(
            r"(N+1)\left(\frac{1}{\varphi} + \frac{1}{\varphi^2}\right)",
            font_size=48, color=WHITE
        )
        sum_expr2.move_to(sum_expr.get_center())
        self.play(ReplacementTransform(sum_expr, sum_expr2))
        self.wait(1)

        sum_expr3 = MathTex(
            r"(N+1)\left(\frac{1}{\varphi} + \frac{1}{\varphi^2}\right) = N+1",
            font_size=48, color=WHITE
        )
        sum_expr3.move_to(sum_expr2.get_center())
        self.play(ReplacementTransform(sum_expr2, sum_expr3))
        self.wait(1)

        final_eq = MathTex(
            r"\left\lfloor \frac{N+1}{\varphi} \right\rfloor + \left\lfloor \frac{N+1}{\varphi^2} \right\rfloor = N",
            font_size=48, color=WHITE
        )
        final_eq.move_to(sum_expr3.get_center())
        self.play(ReplacementTransform(sum_expr3, final_eq))
        self.wait(2)

        # ================= 插入：先淡出所有对象，播放不相交证明 =================
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        self.wait(0.5)

        # ================= 第六部分：Beatty 序列不相交证明 =================
        proof_title = Tex(
            r"证明构造序列不相交",
            tex_template=chinese_template,
            font_size=40,
            color=YELLOW
        )
        proof_title.to_edge(UP, buff=0.4)
        self.play(Write(proof_title))
        self.wait(1)

        line_assume = MathTex(
            r"\exists k \in \mathbb{Z}^+,\, \exists m,n \in \mathbb{Z}^+ \text{ s.t. }"
            r"\lfloor m\varphi \rfloor = \lfloor n\varphi^2 \rfloor = k",
            font_size=36, color=WHITE
        )
        line_assume.next_to(proof_title, DOWN, buff=0.6)
        self.play(Write(line_assume))
        self.wait(1)

        line_delta = MathTex(
            r"m\varphi = k + \delta_1,\quad n\varphi^2 = k + \delta_2,"
            r"\quad 0 \le \delta_1, \delta_2 < 1",
            font_size=36, color=WHITE
        )
        line_delta.next_to(line_assume, DOWN, buff=0.5)
        self.play(Write(line_delta))
        self.wait(1)

        line_sum = MathTex(
            r"m + n = \frac{k+\delta_1}{\varphi} + \frac{k+\delta_2}{\varphi^2}"
            r"= k + \frac{\delta_1}{\varphi} + \frac{\delta_2}{\varphi^2}",
            font_size=36, color=WHITE
        )
        line_sum.next_to(line_delta, DOWN, buff=0.5)
        self.play(Write(line_sum))
        self.wait(1)

        line_ineq = MathTex(
            r"< k + \frac{1}{\varphi} + \frac{1}{\varphi^2} = k + 1",
            font_size=36, color=WHITE
        )
        line_ineq.next_to(line_sum, DOWN, buff=0.5)
        self.play(Write(line_ineq))
        self.wait(2)

        beatty_label = Tex(
            r"Beatty 序列",
            tex_template=chinese_template,
            font_size=40,
            color=ORANGE
        )
        beatty_label.to_edge(DOWN, buff=0.5)
        self.play(Write(beatty_label))
        self.wait(2)

        # ================= 清除第六部分，回到 final_eq 画面 =================
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        self.wait(0.5)

        # 重新显示原来的核心公式、黄色矩形以及左侧相关对象
        self.play(
            FadeIn(formula_D),
            FadeIn(formula_beatty),
            FadeIn(final_eq),
            FadeIn(nphi),
            FadeIn(nphi_sq),
            FadeIn(floor_N1_phi),
            FadeIn(floor_N1_phi2),
        )
        self.play(
            Create(rect_beatty1),
            Create(rect_beatty2),
        )
        self.wait(1)

        # ================= 第五部分：从 Beatty 条件推导 φ² = φ + 1 及取整性质 =================
        # 清除除 D(n) 和 Beatty 条件以外的对象
        to_remove = [
            mob for mob in self.mobjects
            if mob is not formula_D and mob is not formula_beatty
        ]
        if to_remove:
            self.play(*[FadeOut(mob) for mob in to_remove], run_time=0.5)
        self.wait(0.5)

        # 变形：两边同时乘以 φ²
        second_line = MathTex(r"\varphi^2 = \varphi + 1", font_size=48, color=WHITE)
        second_line.move_to(formula_beatty.get_center())
        self.play(ReplacementTransform(formula_beatty, second_line))
        self.wait(1)

        # 变形：φ² - φ = 1
        new_second = MathTex(r"\varphi^2 - \varphi = 1", font_size=48, color=WHITE)
        new_second.move_to(second_line.get_center())
        self.play(ReplacementTransform(second_line, new_second))
        self.wait(1)
        second_line = new_second

        # 变形：n(φ² - φ) = n
        new_second = MathTex(r"n(\varphi^2 - \varphi) = n", font_size=48, color=WHITE)
        new_second.move_to(second_line.get_center())
        self.play(ReplacementTransform(second_line, new_second))
        self.wait(1)
        second_line = new_second

        # 第三行：⌊φ²⌋ - ⌊φ⌋ = φ² - φ
        third_line = MathTex(
            r"\lfloor n\varphi^2\rfloor - \lfloor n\varphi\rfloor = n\varphi^2 - n\varphi",
            font_size=48, color=WHITE
        )
        third_line.next_to(second_line, DOWN, buff=0.8)
        self.play(Write(third_line))
        self.wait(1)

        # 变形：⌊nφ²⌋ - ⌊nφ⌋ = n(φ² - φ)
        new_third = MathTex(
            r"\lfloor n\varphi^2\rfloor - \lfloor n\varphi\rfloor = n(\varphi^2 - \varphi)",
            font_size=48, color=WHITE
        )
        new_third.move_to(third_line.get_center())
        self.play(ReplacementTransform(third_line, new_third))
        self.wait(1)
        third_line = new_third

        # 变形：⌊nφ²⌋ - ⌊nφ⌋ = n
        new_third = MathTex(
            r"\lfloor n\varphi^2\rfloor - \lfloor n\varphi\rfloor = n",
            font_size=48, color=WHITE
        )
        new_third.move_to(third_line.get_center())
        self.play(ReplacementTransform(third_line, new_third))
        self.wait(1)

        # ================= 第七部分：用归纳法证明 Beatty 序列 =================
        # 清除之前所有对象
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        self.wait(0.5)

        # 标题（居中，位置不变）
        title_ind = Tex(
            r"证明黄金 Beatty 序列就是 mex 构造",
            tex_template=chinese_template,
            font_size=40,
            color=YELLOW
        )
        title_ind.to_edge(UP, buff=0.4)
        self.play(Write(title_ind))
        self.wait(1)

        # ---- 第一页：定义、奠基、归纳递推 ----
        define_AB = Tex(
            r"定义 \(A_n = \lfloor n\varphi \rfloor,\ B_n = \lfloor n\varphi^2 \rfloor,\quad n=1,2,\ldots\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        define_AB.next_to(title_ind, DOWN, buff=0.6, aligned_edge=LEFT)
        define_AB.to_edge(LEFT, buff=0.5)
        self.play(Write(define_AB))
        self.wait(1)

        base_case = Tex(
            r"归纳奠基：\(A_1 = 1,\quad B_1 = 2\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        base_case.next_to(define_AB, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(base_case))
        self.wait(1)

        induct_line1 = Tex(
            r"归纳递推证明：若 \(A_i = \operatorname{mex}(S_{i-1})\) \(B_i = \operatorname{mex}(S_{i-1})\)+i",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        induct_line2 = Tex(
            r"对 \(i=1,\ldots,k-1\) 成立，则其对 \(i=k\) 也成立",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        induct_step = VGroup(induct_line1, induct_line2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        induct_step.next_to(base_case, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(induct_step))
        self.wait(1)

        # 等待一秒后，除标题外第一页内容消失
        self.wait(1)
        self.play(
            FadeOut(define_AB),
            FadeOut(base_case),
            FadeOut(induct_step)
        )

        # ---- 第二页：反证法三行（靠左对齐） ----
        assumption = Tex(
            r"假设存在正整数 \(x < A_k\)，且 \(x\) 不在任何 \(A_i, B_i\ (i<k)\) 中",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        assumption.next_to(title_ind, DOWN, buff=1.0)
        assumption.to_edge(LEFT, buff=0.5)
        self.play(Write(assumption))
        self.wait(1)

        contrad1 = Tex(
            r"若 \(x = A_j\)，因 \(A\) 序列严格递增，\(j \ge k \Rightarrow A_j \ge A_k\)，与 \(x < A_k\) 矛盾",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        contrad1.next_to(assumption, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(contrad1))
        self.wait(1)

        contrad2 = Tex(
            r"若 \(x = B_j\)，因 \(B_j = A_j + j \ge A_k + k > A_k\)（当 \(j \ge k\)），也与 \(x < A_k\) 矛盾",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        contrad2.next_to(contrad1, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(contrad2))
        self.wait(1)

        # === 新增：三行矛盾下方出现向下箭头和结论 ===
        arrow_down_second = MathTex(r"\Downarrow", font_size=48, color=YELLOW)
        arrow_down_second.next_to(contrad2, DOWN, buff=0.5)
        self.play(Create(arrow_down_second))

        conclusion_second = Tex(
            r"所有小于 \(A_k\) 的正整数都已经被前 \(k-1\) 对使用过",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        conclusion_second.next_to(arrow_down_second, DOWN, buff=0.5)
        self.play(Write(conclusion_second))
        self.wait(1)

        # 三行矛盾、第二页箭头和结论淡出
        self.play(
            FadeOut(assumption),
            FadeOut(contrad1),
            FadeOut(contrad2),
            FadeOut(arrow_down_second),
            FadeOut(conclusion_second)
        )
        self.wait(0.5)

        # 恢复第一页内容
        self.play(FadeIn(define_AB), FadeIn(base_case), FadeIn(induct_step))
        self.wait(0.5)

        # 显示结论
        conclusion_notused = Tex(
            r"所有小于 \(A_k\) 的正整数都已经被前 \(k-1\) 对使用过",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        conclusion_notused.next_to(induct_step, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(conclusion_notused))
        self.wait(1)

        # 向下箭头 + A_k = mex(S_{k-1})
        arrow_down1 = MathTex(r"\Downarrow", font_size=48, color=YELLOW)
        arrow_down1.next_to(conclusion_notused, DOWN, buff=0.5)
        self.play(Create(arrow_down1))

        A_mex = Tex(
            r"\(A_k = \operatorname{mex}(S_{k-1})\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        A_mex.next_to(arrow_down1, DOWN, buff=0.5)
        self.play(Write(A_mex))
        self.wait(1)

        # 向右箭头 + B_k
        arrow_right = MathTex(r"\Rightarrow", font_size=48, color=YELLOW)
        arrow_right.next_to(A_mex, RIGHT, buff=0.8)
        self.play(Create(arrow_right))

        B_mex = Tex(
            r"\(B_k = A_k + k = \operatorname{mex}(S_{k-1}) + k\)",
            tex_template=chinese_template,
            font_size=36,
            color=WHITE
        )
        B_mex.next_to(arrow_right, RIGHT, buff=0.8)
        self.play(Write(B_mex))
        self.wait(1)   # 停一秒

        # 结论、箭头、A、B 消失
        self.play(
            FadeOut(conclusion_notused),
            FadeOut(arrow_down1),
            FadeOut(A_mex),
            FadeOut(arrow_right),
            FadeOut(B_mex)
        )
        self.wait(0.5)

        # 写“证毕”
        qed = Text("证毕", font="SimHei", font_size=48, color=YELLOW)
        qed.move_to(DOWN * 1.5)  # 下移，避免重叠
        self.play(Write(qed))
        self.wait(1)  # 停一秒

        # 全部淡出（包括标题、第一页内容、证毕）
        self.play(
            FadeOut(title_ind),
            FadeOut(define_AB),
            FadeOut(base_case),
            FadeOut(induct_step),
            FadeOut(qed)
        )
class Test5(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        chinese_template = TexTemplate(
            tex_compiler="xelatex",
            output_format=".xdv",
            preamble=r"\usepackage{ctex}\usepackage{amsmath,amssymb}"
        )

        english_lines = VGroup(
            Tex(r"All truly wise thoughts have been thought already thousands of times;", font_size=36, color=WHITE),
            Tex(r"but to make them truly ours, we must think them over again honestly,", font_size=36, color=WHITE),
            Tex(r"till they take root in our personal experience.", font_size=36, color=WHITE)
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        chinese_lines = VGroup(
            Tex(r"所有真正智慧的思想，都已被思考过无数次；", tex_template=chinese_template, font_size=36, color=WHITE),
            Tex(r"但要让它们真正成为我们的，就必须诚实地重新思考，", tex_template=chinese_template, font_size=36, color=WHITE),
            Tex(r"直到它们扎根于我们的个人经验。", tex_template=chinese_template, font_size=36, color=WHITE)
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        quote_group = VGroup(english_lines, chinese_lines).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        quote_group.center().shift(UP * 1.5)

        source = Tex(r"—— Johann Wolfgang von Goethe（歌德）", tex_template=chinese_template, font_size=28, color=YELLOW)
        source.next_to(quote_group, DOWN, buff=0.6, aligned_edge=RIGHT)

        # 同步书写动画
        en_anims = [Write(line) for line in english_lines]
        zh_anims = [Write(line) for line in chinese_lines]

        self.play(
            LaggedStart(*en_anims, lag_ratio=0.3),
            LaggedStart(*zh_anims, lag_ratio=0.3),
            run_time=3
        )
        self.wait(0.4)
        source.move_to(source.get_center()+LEFT*0.5)
        self.play(Write(source,run_time=0.8))
        self.wait(2)

        self.play(FadeOut(quote_group), FadeOut(source), run_time=1.5)
        self.wait(0.5)

class Test6(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # ================= 左侧：整除推导 =================
        # 三行居中对齐，整体靠左，使箭头位于第一行公式中间下方
        left_group = VGroup(
            MathTex(r"3 \mid (a+b+c+d)", font_size=48, color=WHITE),
            MathTex(r"\Downarrow", font_size=48, color=YELLOW),
            MathTex(r"3 \mid \overline{abcd}", font_size=48, color=WHITE)
        ).arrange(DOWN, buff=0.5, aligned_edge=ORIGIN)  # 居中对齐
        left_group.to_edge(LEFT, buff=0.8)

        self.play(Write(left_group[0]))
        self.wait(0.8)
        self.play(Write(left_group[1]))
        self.wait(0.3)
        self.play(Write(left_group[2]))
        self.wait(1)

        # ================= 右侧：三角形与垂心 =================
        # 三角形顶点（锐角三角形，确保垂足在线段上）
        A = np.array([-2, -2, 0])
        B = np.array([2, -1, 0])
        C = np.array([-1, 2, 0])

        # 平移量，将三角形放到右侧
        shift_vec = RIGHT * 3.5 + UP * 0.5

        triangle = Polygon(A, B, C, color=WHITE, stroke_width=3)
        triangle.shift(shift_vec)
        self.play(Create(triangle))
        self.wait(0.5)

        # 辅助函数：计算点到直线的垂足
        def foot_of_perpendicular(point, line_pt1, line_pt2):
            v = line_pt2 - line_pt1
            w = point - line_pt1
            t = np.dot(w, v) / np.dot(v, v)
            return line_pt1 + t * v

        # 计算三个垂足（原始坐标，未平移）
        F_A = foot_of_perpendicular(A, B, C)  # 高线从 A 到 BC
        F_B = foot_of_perpendicular(B, A, C)  # 高线从 B 到 AC
        F_C = foot_of_perpendicular(C, A, B)  # 高线从 C 到 AB

        # 平移后的垂足坐标
        F_A_shift = F_A + shift_vec
        F_B_shift = F_B + shift_vec
        F_C_shift = F_C + shift_vec

        # 三条高线（虚线，从顶点到垂足）
        h_A = DashedLine(A + shift_vec, F_A_shift, color=BLUE, stroke_width=2)
        h_B = DashedLine(B + shift_vec, F_B_shift, color=BLUE, stroke_width=2)
        h_C = DashedLine(C + shift_vec, F_C_shift, color=BLUE, stroke_width=2)

        # 三条高线同时出现
        self.play(Create(h_A), Create(h_B), Create(h_C), run_time=1.5)
        self.wait(0.5)

        # 在垂足处添加直角符号
        # 底边线段（用于构造直角符号）
        # A 到 BC：垂足 F_A，底边可选 BC
        base_BC = Line(B + shift_vec, C + shift_vec)
        # B 到 AC：垂足 F_B，底边 AC
        base_AC = Line(A + shift_vec, C + shift_vec)
        # C 到 AB：垂足 F_C，底边 AB
        base_AB = Line(A + shift_vec, B + shift_vec)

        # 创建直角符号（小方块）
        right_angle_A = RightAngle(
            Line(F_A_shift, A + shift_vec),   # 高线方向的一段
            Line(F_A_shift, B + shift_vec),   # 底边方向的一段
            length=0.25,
            color=WHITE
        )
        right_angle_B = RightAngle(
            Line(F_B_shift, B + shift_vec),
            Line(F_B_shift, A + shift_vec),
            length=0.25,
            color=WHITE
        )
        right_angle_C = RightAngle(
            Line(F_C_shift, C + shift_vec),
            Line(F_C_shift, A + shift_vec),
            length=0.25,
            color=WHITE
        )

        self.play(
            Create(right_angle_A),
            Create(right_angle_B),
            Create(right_angle_C),
            run_time=1.0
        )
        self.wait(0.5)

        # 垂心坐标（三条高线交点）
        H = np.array([-0.4, -0.4, 0]) + shift_vec  # 需要根据实际三角形计算，这里给出近似值
        orthocenter_dot = Dot(H, color=RED, radius=0.08)  # 简单红色小圆点

        self.play(FadeIn(orthocenter_dot), run_time=0.6)
        self.wait(1.5)

         # 淡出所有元素
        self.play(
            FadeOut(left_group),
            FadeOut(triangle),
            FadeOut(h_A),
            FadeOut(h_B),
            FadeOut(h_C),
            FadeOut(right_angle_A),
            FadeOut(right_angle_B),
            FadeOut(right_angle_C),
            FadeOut(orthocenter_dot),
            run_time=1.5
        )
        self.wait(0.5)