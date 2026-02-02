# 数学题目生成算法

## 算法设计原则

### 教育性原则
- 题目应符合学生认知水平
- 难度循序渐进
- 覆盖重要知识点

### 多样性原则
- 避免题目重复
- 数字分布均匀
- 题型变化多样

### 可控性原则
- 参数可调节
- 难度可控制
- 输出格式可定制

## 基本生成算法

### 随机数生成
```python
import random

def generate_number(min_val, max_val):
    """生成指定范围内的随机整数"""
    return random.randint(min_val, max_val)

def generate_numbers(count, min_val, max_val, unique=False):
    """生成多个随机数"""
    numbers = []
    while len(numbers) < count:
        num = generate_number(min_val, max_val)
        if not unique or num not in numbers:
            numbers.append(num)
    return numbers
```

### 题目类型判断
```python
def should_generate_addition():
    """随机决定是否生成加法题目"""
    return random.choice([True, False])

def get_operation_type(mix_ratio=0.5):
    """
    获取运算类型

    参数:
        mix_ratio: 加法题目比例（0-1之间）

    返回:
        'addition' 或 'subtraction'
    """
    return 'addition' if random.random() < mix_ratio else 'subtraction'
```

## 加法题目生成

### 基本加法
```python
def generate_addition(min_val, max_val, allow_carry=True):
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
        # 允许进位，b可以是任意值
        b = random.randint(min_val, max_val)
    else:
        # 不允许进位
        max_b = 9 - (a % 10)  # 确保个位相加不超过9
        b = random.randint(min_val, min(max_val, max_b))

    return a, b
```

### 控制结果范围
```python
def generate_addition_with_limit(min_val, max_val, max_result=None):
    """
    生成加法题目，控制结果范围

    参数:
        min_val: 最小数值
        max_val: 最大数值
        max_result: 最大结果值

    返回:
        (a, b): 两个加数
    """
    if max_result is None:
        max_result = max_val * 2

    a = random.randint(min_val, max_val)

    # 计算b的最大可能值
    max_b = min(max_val, max_result - a)
    if max_b < min_val:
        # 如果a太大，重新生成
        return generate_addition_with_limit(min_val, max_val, max_result)

    b = random.randint(min_val, max_b)
    return a, b
```

## 减法题目生成

### 基本减法
```python
def generate_subtraction(min_val, max_val, allow_borrow=True):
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
        # 允许借位，b可以小于等于a
        b = random.randint(min_val, a)
    else:
        # 不允许借位（个位够减）
        min_b = a % 10  # a的个位数
        b = random.randint(min_val, a)
        # 调整b，确保个位够减
        while b % 10 > min_b:
            b = random.randint(min_val, a)

    # 避免结果为0
    if a == b:
        b = random.randint(min_val, a - 1) if a > min_val else a

    return a, b
```

### 确保非负结果
```python
def generate_nonnegative_subtraction(min_val, max_val):
    """
    生成结果非负的减法题目

    参数:
        min_val: 最小数值
        max_val: 最大数值

    返回:
        (a, b): 被减数和减数，保证a ≥ b
    """
    a = random.randint(min_val, max_val)
    b = random.randint(min_val, a)

    # 避免结果为0
    while a == b:
        if a > min_val:
            b = random.randint(min_val, a - 1)
        else:
            # 如果a已经是最小值，增加a
            a = random.randint(min_val + 1, max_val)
            b = random.randint(min_val, a)

    return a, b
```

## 题目去重

### 基于表达式的去重
```python
class ProblemGenerator:
    def __init__(self):
        self.generated_problems = set()

    def generate_unique_problem(self, min_val, max_val, operation='mixed'):
        """
        生成唯一的题目

        参数:
            min_val: 最小数值
            max_val: 最大数值
            operation: 运算类型 ('addition', 'subtraction', 'mixed')

        返回:
            (problem_str, a, b, op): 题目字符串和组件
        """
        max_attempts = 100  # 防止无限循环
        for _ in range(max_attempts):
            # 生成题目
            if operation == 'addition' or (operation == 'mixed' and random.choice([True, False])):
                a, b = generate_addition(min_val, max_val)
                op = '+'
                problem_str = f"{a} {op} {b}"
            else:
                a, b = generate_subtraction(min_val, max_val)
                op = '-'
                problem_str = f"{a} {op} {b}"

            # 检查是否重复
            # 同时检查交换律等效的题目（对于加法）
            if op == '+':
                equivalent_str = f"{b} {op} {a}"
                if problem_str not in self.generated_problems and equivalent_str not in self.generated_problems:
                    self.generated_problems.add(problem_str)
                    return problem_str, a, b, op
            else:
                if problem_str not in self.generated_problems:
                    self.generated_problems.add(problem_str)
                    return problem_str, a, b, op

        # 如果无法生成唯一题目，返回任意题目
        return problem_str, a, b, op
```

### 基于数字组合的去重
```python
def generate_with_digit_constraint(min_val, max_val, used_combinations):
    """
    基于数字组合去重

    参数:
        min_val: 最小数值
        max_val: 最大数值
        used_combinations: 已使用的数字组合集合

    返回:
        新的数字组合
    """
    max_attempts = 50
    for _ in range(max_attempts):
        a = random.randint(min_val, max_val)
        b = random.randint(min_val, max_val)

        # 创建组合键（排序后，考虑运算类型）
        combination = tuple(sorted([a, b]))

        if combination not in used_combinations:
            used_combinations.add(combination)
            return a, b

    # 如果无法找到新组合，返回任意组合
    a = random.randint(min_val, max_val)
    b = random.randint(min_val, max_val)
    return a, b
```

## 难度分级算法

### 简单难度（一级）
```python
def generate_easy_problem(min_val, max_val):
    """生成简单难度题目"""
    # 选择运算类型
    if random.choice([True, False]):
        # 简单加法：不需要进位
        a = random.randint(min_val, max_val)
        # 确保b是一位数且不会导致进位
        max_b = min(9, max_val, 9 - (a % 10))
        b = random.randint(1, max_b) if max_b >= 1 else 1
        return f"{a} + {b} = ", 'addition'
    else:
        # 简单减法：不需要借位
        a = random.randint(min_val, max_val)
        # 确保b的个位小于等于a的个位
        a_ones = a % 10
        b = random.randint(1, a)
        while b % 10 > a_ones:
            b = random.randint(1, a)
        return f"{a} - {b} = ", 'subtraction'
```

### 中等难度（二级）
```python
def generate_medium_problem(min_val, max_val):
    """生成中等难度题目"""
    # 50%几率包含进位/借位
    if random.choice([True, False]):
        # 包含进位/借位的题目
        if random.choice([True, False]):
            # 进位加法
            a = random.randint(min_val, max_val)
            # 选择b使得个位相加大于9
            min_b = 10 - (a % 10)
            b = random.randint(min_b, min(9, max_val))
            return f"{a} + {b} = ", 'addition'
        else:
            # 借位减法
            a = random.randint(min_val, max_val)
            # 选择b使得个位不够减
            min_b = (a % 10) + 1
            b = random.randint(min_b, a)
            return f"{a} - {b} = ", 'subtraction'
    else:
        # 标准题目
        return generate_easy_problem(min_val, max_val)
```

### 挑战难度（三级）
```python
def generate_hard_problem(min_val, max_val):
    """生成挑战难度题目"""
    # 更多变化和复杂性
    option = random.randint(1, 3)

    if option == 1:
        # 较大数字的加法
        a = random.randint(max_val // 2, max_val)
        b = random.randint(max_val // 2, max_val)
        return f"{a} + {b} = ", 'addition'

    elif option == 2:
        # 需要多次借位的减法
        a = random.randint(min_val + 20, max_val) if max_val > min_val + 20 else max_val
        b = random.randint(a - 10, a - 1) if a > min_val + 10 else random.randint(min_val, a - 1)
        return f"{a} - {b} = ", 'subtraction'

    else:
        # 数字接近，需要仔细计算
        a = random.randint(min_val, max_val)
        b = random.randint(max(1, a - 5), a - 1) if a > min_val + 5 else random.randint(min_val, a - 1)
        return f"{a} - {b} = ", 'subtraction'
```

## 批量生成算法

### 基础批量生成
```python
def generate_batch_problems(count, min_val, max_val, difficulty='medium', operation='mixed'):
    """
    批量生成题目

    参数:
        count: 题目数量
        min_val: 最小数值
        max_val: 最大数值
        difficulty: 难度级别 ('easy', 'medium', 'hard')
        operation: 运算类型 ('addition', 'subtraction', 'mixed')

    返回:
        题目列表
    """
    problems = []
    generator = ProblemGenerator()

    for i in range(count):
        # 根据难度选择生成函数
        if difficulty == 'easy':
            problem_str, op_type = generate_easy_problem(min_val, max_val)
        elif difficulty == 'hard':
            problem_str, op_type = generate_hard_problem(min_val, max_val)
        else:  # medium
            problem_str, op_type = generate_medium_problem(min_val, max_val)

        # 检查运算类型是否符合要求
        if operation != 'mixed':
            if operation == 'addition' and op_type != 'addition':
                # 重新生成加法题目
                a, b = generate_addition(min_val, max_val)
                problem_str = f"{a} + {b} = "
            elif operation == 'subtraction' and op_type != 'subtraction':
                # 重新生成减法题目
                a, b = generate_subtraction(min_val, max_val)
                problem_str = f"{a} - {b} = "

        problems.append(f"{i+1}. {problem_str}")

    return problems
```

### 智能批量生成
```python
def generate_smart_batch(count, min_val, max_val, **kwargs):
    """
    智能批量生成题目

    额外参数:
        ensure_variety: 确保多样性 (默认True)
        progress_difficulty: 难度逐渐增加 (默认False)
        include_review: 包含复习题目 (默认False)
    """
    problems = []

    ensure_variety = kwargs.get('ensure_variety', True)
    progress_difficulty = kwargs.get('progress_difficulty', False)
    include_review = kwargs.get('include_review', False)

    used_combinations = set() if ensure_variety else None

    for i in range(count):
        # 动态调整难度
        if progress_difficulty:
            progress_ratio = i / count
            if progress_ratio < 0.3:
                current_difficulty = 'easy'
            elif progress_ratio < 0.7:
                current_difficulty = 'medium'
            else:
                current_difficulty = 'hard'
        else:
            current_difficulty = kwargs.get('difficulty', 'medium')

        # 生成题目
        if current_difficulty == 'easy':
            problem_str, _ = generate_easy_problem(min_val, max_val)
        elif current_difficulty == 'hard':
            problem_str, _ = generate_hard_problem(min_val, max_val)
        else:
            problem_str, _ = generate_medium_problem(min_val, max_val)

        # 去重检查
        if ensure_variety and used_combinations is not None:
            # 提取数字进行去重检查
            # 简单实现：检查整个题目字符串
            if problem_str in [p.split('. ')[1] for p in problems]:
                # 重新生成
                continue

        problems.append(f"{i+1}. {problem_str}")

    # 添加复习题目
    if include_review and len(problems) > 5:
        review_indices = random.sample(range(len(problems)), min(3, len(problems) // 2))
        for idx in review_indices:
            problems.append(f"R{i+1}. {problems[idx].split('. ')[1]}")

    return problems
```

## 输出格式化

### 基础格式化
```python
def format_problems(problems, columns=1, show_answers=False):
    """
    格式化题目输出

    参数:
        problems: 题目列表
        columns: 列数
        show_answers: 是否显示答案

    返回:
        格式化后的字符串
    """
    if columns <= 1:
        return '\n'.join(problems)

    # 多列格式化
    col_height = (len(problems) + columns - 1) // columns
    formatted = []

    for row in range(col_height):
        row_items = []
        for col in range(columns):
            idx = row + col * col_height
            if idx < len(problems):
                row_items.append(problems[idx])
        formatted.append('    '.join(row_items))

    return '\n'.join(formatted)
```

### 添加答案
```python
def add_answers(problems):
    """为题目添加答案"""
    result = []
    for problem in problems:
        # 解析题目
        problem_str = problem.split('. ', 1)[1] if '. ' in problem else problem
        problem_str = problem_str.strip().rstrip('= ')

        if '+' in problem_str:
            a, b = map(int, problem_str.split(' + '))
            answer = a + b
            op = '+'
        else:
            a, b = map(int, problem_str.split(' - '))
            answer = a - b
            op = '-'

        result.append(f"{problem}{answer}")

    return result
```

## 质量评估

### 题目质量指标
```python
def evaluate_problem_quality(problem_str, min_val, max_val):
    """
    评估题目质量

    返回:
        质量分数 (0-10)
    """
    score = 5  # 基础分

    # 解析题目
    if '+' in problem_str:
        a, b = map(int, problem_str.split(' + '))
        result = a + b

        # 检查是否在合理范围内
        if min_val <= a <= max_val and min_val <= b <= max_val:
            score += 1

        # 检查结果是否合理
        if result <= max_val * 1.5:
            score += 1

        # 检查是否需要进位
        if (a % 10) + (b % 10) >= 10:
            score += 1  # 有进位，增加难度分

    else:  # 减法
        a, b = map(int, problem_str.split(' - '))
        result = a - b

        # 检查是否在合理范围内
        if min_val <= a <= max_val and min_val <= b <= max_val:
            score += 1

        # 检查结果是否非负
        if result >= 0:
            score += 1

        # 检查是否需要借位
        if (a % 10) < (b % 10):
            score += 1  # 有借位，增加难度分

    # 检查数字是否过于简单
    if a == b or a == 0 or b == 0:
        score -= 1

    return min(10, max(0, score))
```

### 批量评估
```python
def evaluate_batch_quality(problems, min_val, max_val):
    """评估批量题目质量"""
    scores = []
    for problem in problems:
        problem_str = problem.split('. ', 1)[1] if '. ' in problem else problem
        score = evaluate_problem_quality(problem_str, min_val, max_val)
        scores.append(score)

    avg_score = sum(scores) / len(scores) if scores else 0
    min_score = min(scores) if scores else 0
    max_score = max(scores) if scores else 0

    return {
        'average': avg_score,
        'min': min_score,
        'max': max_score,
        'distribution': scores
    }
```

## 优化建议

### 性能优化
1. **缓存常用组合**：预计算常用数字组合
2. **批量预生成**：提前生成题目池
3. **并行生成**：多线程生成题目

### 质量优化
1. **动态难度调整**：根据生成情况调整参数
2. **反馈学习**：记录用户偏好，优化生成策略
3. **多样性保证**：确保数字和题型分布均匀

### 扩展性设计
1. **插件化架构**：支持新的题目类型
2. **配置驱动**：通过配置文件调整参数
3. **模板系统**：支持不同输出格式