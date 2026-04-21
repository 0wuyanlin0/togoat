"""
ToGoat - 目标导向型多智能体系统

一个使多智能体系统能够持续运行数百小时解决复杂问题的框架。
"""

from .togoat import (
    BaseAgent,
    Subagent,
    MasterAgent,
    AgentStatus,
    create_togoat_system,
    create_togoat_system_with_multiple_agents,
    main
)

__version__ = '0.1.0'
__all__ = [
    'BaseAgent',
    'Subagent',
    'MasterAgent',
    'AgentStatus',
    'create_togoat_system',
    'create_togoat_system_with_multiple_agents',
    'main'
]
