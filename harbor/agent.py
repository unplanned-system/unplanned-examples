"""An agent for Harbor that runs on your side and sends plain commands. This one looks around and repairs nothing: put your
own agent in its place.

    harbor run -p <task folder> -a agent:LookingAgent \\
        --env unplanned.adapters.harbor:UnplannedEnvironment \\
        --verifier unplanned.adapters.harbor:UnplannedVerifier
"""

from __future__ import annotations

from harbor.agents.base import BaseAgent
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext


class LookingAgent(BaseAgent):
    @staticmethod
    def name() -> str:
        return "looking-agent"

    def version(self) -> str | None:
        return "1"

    async def setup(self, environment: BaseEnvironment) -> None:
        """Nothing is installed in the world, and nothing has to be."""

    async def run(self, instruction: str, environment: BaseEnvironment, context: AgentContext) -> None:
        self.logger.info("the task: %s", instruction)
        for command in ("uptime", "systemctl --failed --no-pager"):
            result = await environment.exec(command)  # one of the world's turns
            self.logger.info("$ %s\n%s%s[exit code %s]", command, result.stdout, result.stderr, result.return_code)
