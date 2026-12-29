from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.ollama import OllamaChatCompletion

from app.core.config import OLLAMA_HOST, OLLAMA_MODEL
from app.plugins.insurance_calculator import InsuranceCalculatorPlugin


def create_kernel() -> Kernel:
    """Create and configure the AI kernel with insurance plugins."""

    kernel = Kernel()

    ollama_service = OllamaChatCompletion(
        service_id="ollama_local",
        ai_model_id=OLLAMA_MODEL,
        host=OLLAMA_HOST
    )

    kernel.add_service(ollama_service)

    kernel.add_plugin(
        InsuranceCalculatorPlugin(),
        plugin_name="insurance_calculator"
    )

    return kernel
