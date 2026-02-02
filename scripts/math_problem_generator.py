#!/usr/bin/env python3
"""
小学生数学题目生成器

这个脚本演示如何生成指定范围内的小学生加减法题目。
支持自定义范围、题目数量、难度级别和运算类型。
"""

import random
import sys
from typing import List, Tuple, Optional

class MathProblemGenerator:
    """数学题目生成器"""

    def __init__(self):
        self.generated_problems = set()

    def generate_addition(self, min_val: int, max_val: int, allow_carry: bool = True) -> Tuple[int, int]:
        """
        生成加法题目

        参数:
            min_val: 最小数值
            max_val: 最大数值
            allow_carry: 是否允许进位

        返回:
            (a, b): 两个加数
        """
        a = random.randint(min_val, max_val)

        if allow_carry:
            # 允许进位
            b = random.randint(min_val, max_val)
        else:
            # 不允许进位：确保个位相加不超过9
            a_ones = a % 10
            max_ones = 9 - a_ones
            # 检查范围是否有效
            upper_bound = min(max_val, max_ones)
            if upper_bound < min_val:
                # 如果范围无效，重新生成a（或者允许进位）
                # 这里选择重新生成a
                a = random.randint(min_val, max_val)
                a_ones = a % 10
                max_ones = 9 - a_ones
                upper_bound = min(max_val, max_ones)
                # 如果仍然无效，允许进位
                if upper_bound < min_val:
                    b = random.randint(min_val, max_val)
                else:
                    b = random.randint(min_val, upper_bound)
            else:
                b = random.randint(min_val, upper_bound)

        return a, b

    def generate_subtraction(self, min_val: int, max_val: int, allow_borrow: bool = True) -> Tuple[int, int]:
        """
        生成减法题目

        参数:
            min_val: 最小数值
            max_val: 最大数值
            allow_borrow: 是否允许借位

        返回:
            (a, b): 被减数和减数
        """
        a = random.randint(min_val, max_val)

        if allow_borrow:
            # 允许借位
            b = random.randint(min_val, a)
        else:
            # 不允许借位：确保个位够减
            a_ones = a % 10
            # 找到个位小于等于a_ones的b
            b = random.randint(min_val, a)
            while b % 10 > a_ones:
                b = random.randint(min_val, a)

        # 避免结果为0
        if a == b and a > min_val:
            b = random.randint(min_val, a - 1)

        return a, b

    def generate_unique_problem(self, min_val: int, max_val: int,
                                operation: str = 'mixed',
                                difficulty: str = 'medium') -> Tuple[str, str]:
        """
        生成唯一题目

        参数:
            min_val: 最小数值
            max_val: 最大数值
            operation: 运算类型 ('addition', 'subtraction', 'mixed')
            difficulty: 难度级别 ('easy', 'medium', 'hard')

        返回:
            (problem_str, operation_type): 题目字符串和运算类型
        """
        max_attempts = 50
        for _ in range(max_attempts):
            # 决定运算类型
            if operation == 'addition':
                op_type = 'addition'
            elif operation == 'subtraction':
                op_type = 'subtraction'
            else:  # mixed
                op_type = 'addition' if random.random() < 0.5 else 'subtraction'

            # 根据难度调整参数
            if difficulty == 'easy':
                allow_carry = False
                allow_borrow = False
            elif difficulty == 'hard':
                allow_carry = True
                allow_borrow = True
                # 对于困难难度，增加进位/借位几率
                if op_type == 'addition' and random.random() < 0.7:
                    # 确保进位
                    a = random.randint(min_val, max_val)
                    min_b = 10 - (a % 10)
                    b = random.randint(min_b, min(9, max_val)) if min_b <= max_val else random.randint(min_val, max_val)
                    problem_str = f"{a} + {b}"
                elif op_type == 'subtraction' and random.random() < 0.7:
                    # 确保借位
                    a = random.randint(min_val, max_val)
                    min_b = (a % 10) + 1
                    b = random.randint(min_b, a) if min_b <= a else random.randint(min_val, a)
                    problem_str = f"{a} - {b}"
                else:
                    # 普通生成
                    if op_type == 'addition':
                        a, b = self.generate_addition(min_val, max_val, allow_carry)
                        problem_str = f"{a} + {b}"
                    else:
                        a, b = self.generate_subtraction(min_val, max_val, allow_borrow)
                        problem_str = f"{a} - {b}"
            else:  # medium
                allow_carry = random.random() < 0.5  # 50%几率进位
                allow_borrow = random.random() < 0.5  # 50%几率借位
                if op_type == 'addition':
                    a, b = self.generate_addition(min_val, max_val, allow_carry)
                    problem_str = f"{a} + {b}"
                else:
                    a, b = self.generate_subtraction(min_val, max_val, allow_borrow)
                    problem_str = f"{a} - {b}"

            # 检查重复（考虑交换律）
            if op_type == 'addition':
                equivalent_str = f"{b} + {a}"
                if problem_str not in self.generated_problems and equivalent_str not in self.generated_problems:
                    self.generated_problems.add(problem_str)
                    return f"{problem_str} = ", op_type
            else:
                if problem_str not in self.generated_problems:
                    self.generated_problems.add(problem_str)
                    return f"{problem_str} = ", op_type

        # 如果无法生成唯一题目，返回任意题目
        return f"{problem_str} = ", op_type

    def generate_batch(self, count: int, min_val: int, max_val: int,
                       operation: str = 'mixed', difficulty: str = 'medium') -> List[str]:
        """
        批量生成题目

        参数:
            count: 题目数量
            min_val: 最小数值
            max_val: 最大数值
            operation: 运算类型
            difficulty: 难度级别

        返回:
            题目列表，格式如 ["1. 12 + 5 = ", "2. 18 - 7 = "]
        """
        problems = []
        self.generated_problems.clear()  # 清空历史记录

        for i in range(count):
            problem_str, _ = self.generate_unique_problem(min_val, max_val, operation, difficulty)
            problems.append(f"{i+1}. {problem_str}")

        return problems

    def calculate_answer(self, problem_str: str) -> Optional[int]:
        """
        计算题目答案

        参数:
            problem_str: 题目字符串，如 "12 + 5 = " 或 "18 - 7 = "

        返回:
            答案整数，如果解析失败返回None
        """
        # 清理字符串
        problem_str = problem_str.strip().rstrip('= ')

        try:
            if '+' in problem_str:
                a, b = map(int, problem_str.split(' + '))
                return a + b
            elif '-' in problem_str:
                a, b = map(int, problem_str.split(' - '))
                return a - b
            else:
                return None
        except (ValueError, TypeError):
            return None

    def generate_with_answers(self, count: int, min_val: int, max_val: int,
                              operation: str = 'mixed', difficulty: str = 'medium') -> List[str]:
        """
        生成题目和答案

        返回:
            题目和答案列表，格式如 ["1. 12 + 5 = 17", "2. 18 - 7 = 11"]
        """
        problems = self.generate_batch(count, min_val, max_val, operation, difficulty)
        result = []

        for problem in problems:
            # 提取题目部分
            problem_part = problem.split('. ', 1)[1]
            answer = self.calculate_answer(problem_part)
            if answer is not None:
                result.append(f"{problem}{answer}")
            else:
                result.append(problem)

        return result

def validate_range(min_val: int, max_val: int) -> Tuple[bool, str]:
    """验证数字范围是否有效"""
    if min_val < 0:
        return False, "最小值不能小于0"
    if max_val < min_val:
        return False, "最大值必须大于或等于最小值"
    if max_val - min_val < 5:
        return False, "范围太小，建议范围至少包含5个数字"
    if max_val > 100:
        return False, "最大值建议不超过100（适合小学生的范围）"
    return True, "范围有效"

def format_output(problems: List[str], columns: int = 1, show_answers: bool = False) -> str:
    """
    格式化输出

    参数:
        problems: 题目列表
        columns: 输出列数
        show_answers: 是否显示答案

    返回:
        格式化后的字符串
    """
    if not show_answers:
        # 移除答案（如果存在）
        cleaned_problems = []
        for problem in problems:
            if '=' in problem and problem.count('=') == 2:  # 有答案的情况
                # 移除答案部分
                problem = problem[:problem.rfind('=')].rstrip() + '= '
            cleaned_problems.append(problem)
        problems = cleaned_problems

    if columns <= 1:
        return '\n'.join(problems)

    # 多列格式化
    col_height = (len(problems) + columns - 1) // columns
    formatted_lines = []

    for row in range(col_height):
        row_items = []
        for col in range(columns):
            idx = row + col * col_height
            if idx < len(problems):
                row_items.append(problems[idx])
        formatted_lines.append('    '.join(row_items))

    return '\n'.join(formatted_lines)

def main():
    """主函数：演示脚本用法"""
    print("小学生数学题目生成器")
    print("=" * 60)

    # 创建生成器
    generator = MathProblemGenerator()

    # 示例1：生成[10,20]范围内的15个题目
    print("\n示例1: [10,20]范围内的15个加减法题目")
    print("-" * 40)
    problems1 = generator.generate_batch(15, 10, 20, operation='mixed', difficulty='medium')
    print(format_output(problems1, columns=2))

    # 示例2：生成只有加法的题目
    print("\n\n示例2: [10,15]范围内的10个加法题目")
    print("-" * 40)
    problems2 = generator.generate_batch(10, 10, 15, operation='addition', difficulty='easy')
    print(format_output(problems2))

    # 示例3：生成带答案的题目
    print("\n\n示例3: [10,20]范围内的8个题目（带答案）")
    print("-" * 40)
    problems3 = generator.generate_with_answers(8, 10, 20, operation='mixed', difficulty='medium')
    print(format_output(problems3, show_answers=True))

    # 示例4：挑战难度的题目
    print("\n\n示例4: [10,20]范围内的6个挑战难度题目")
    print("-" * 40)
    problems4 = generator.generate_batch(6, 10, 20, operation='mixed', difficulty='hard')
    print(format_output(problems4))

    print("\n" + "=" * 60)
    print("使用方法：")
    print("  1. 作为模块导入: from math_problem_generator import MathProblemGenerator")
    print("  2. 命令行使用: python math_problem_generator.py <数量> <最小值> <最大值> [运算] [难度]")
    print("  3. 运算选项: addition, subtraction, mixed (默认)")
    print("  4. 难度选项: easy, medium (默认), hard")

def command_line_interface():
    """命令行接口"""
    if len(sys.argv) < 4:
        print("使用方法: python math_problem_generator.py <数量> <最小值> <最大值> [运算] [难度]")
        print("示例: python math_problem_generator.py 15 10 20 mixed medium")
        print("示例: python math_problem_generator.py 10 5 15 addition easy")
        sys.exit(1)

    try:
        count = int(sys.argv[1])
        min_val = int(sys.argv[2])
        max_val = int(sys.argv[3])

        operation = sys.argv[4] if len(sys.argv) > 4 else 'mixed'
        difficulty = sys.argv[5] if len(sys.argv) > 5 else 'medium'

        # 验证参数
        if count < 1 or count > 50:
            print("错误: 题目数量应在1-50之间")
            sys.exit(1)

        is_valid, message = validate_range(min_val, max_val)
        if not is_valid:
            print(f"错误: {message}")
            sys.exit(1)

        if operation not in ['addition', 'subtraction', 'mixed']:
            print("错误: 运算类型必须是 'addition', 'subtraction' 或 'mixed'")
            sys.exit(1)

        if difficulty not in ['easy', 'medium', 'hard']:
            print("错误: 难度级别必须是 'easy', 'medium' 或 'hard'")
            sys.exit(1)

        # 生成题目
        generator = MathProblemGenerator()
        problems = generator.generate_batch(count, min_val, max_val, operation, difficulty)

        # 输出
        print(f"生成的题目（范围[{min_val},{max_val}]，{count}个，{operation}，{difficulty}难度）：")
        print("-" * 50)
        print(format_output(problems, columns=2))

        # 可选：也提供答案
        print("\n答案：")
        print("-" * 50)
        answers = generator.generate_with_answers(count, min_val, max_val, operation, difficulty)
        print(format_output(answers, show_answers=True))

    except ValueError as e:
        print(f"参数错误: {e}")
        print("请确保数量、最小值和最大值都是整数")
        sys.exit(1)
    except Exception as e:
        print(f"生成题目时出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        command_line_interface()
    else:
        main()