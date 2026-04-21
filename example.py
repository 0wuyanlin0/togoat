#!/usr/bin/env python3
"""
ToGoat系统使用示例
"""

from togoat import create_togoat_system, create_togoat_system_with_multiple_agents


def example_1():
    """示例1：TypeScript编译器开发"""
    print("\n===== 示例1：TypeScript编译器开发 =====")
    
    goal = "编写一个C++实现的TypeScript编译器，正确地将TypeScript编译成JavaScript，包括完整的文档和单元测试。"
    criteria = "确保TypeScript编译器成功编译并生成2,000个全面的TypeScript测试用例文件，涵盖尽可能多的TypeScript语法特性。确认C++ TypeScript编译器正确地将代码编译成JavaScript。然后，在Node.js上运行这个编译器和官方tsc编译器的输出，验证两个生成的JavaScript文件产生相同的输出。"
    
    # 创建并运行系统
    system = create_togoat_system(goal, criteria)
    
    # 打印系统信息
    print("系统信息:")
    import json
    print(json.dumps(system.get_system_info(), indent=2, ensure_ascii=False))
    
    # 运行系统
    results = system.run(max_iterations=2)  # 限制迭代次数，便于测试
    
    # 输出结果
    print("\n任务结果:")
    print(json.dumps(results, indent=2, ensure_ascii=False))


def example_2():
    """示例2：SQLite数据库实现"""
    print("\n===== 示例2：SQLite数据库实现 =====")
    
    goal = "使用Rust语言实现一个功能完整的SQLite数据库，包括核心SQL功能和存储引擎。"
    criteria = "确保实现的SQLite数据库能够成功执行1,000个SQL测试用例，包括查询、插入、更新、删除等操作。验证与官方SQLite数据库在相同输入下产生相同的输出结果。"
    
    # 创建并运行系统（使用多个子智能体）
    system = create_togoat_system_with_multiple_agents(goal, criteria, agent_count=2)
    
    # 打印系统信息
    print("系统信息:")
    import json
    print(json.dumps(system.get_system_info(), indent=2, ensure_ascii=False))
    
    # 运行系统
    results = system.run(max_iterations=2)  # 限制迭代次数，便于测试
    
    # 输出结果
    print("\n任务结果:")
    print(json.dumps(results, indent=2, ensure_ascii=False))


def main():
    """运行示例"""
    print("ToGoat系统使用示例")
    print("=" * 50)
    
    # 运行示例1
    example_1()
    
    # 运行示例2
    example_2()


if __name__ == "__main__":
    main()