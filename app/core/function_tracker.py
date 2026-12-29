from semantic_kernel.filters import FilterTypes


async def track_function_invocation(context, next):
    """Track actual Semantic Kernel function executions."""

    function_name = context.function.name
    plugin_name = context.function.plugin_name

    print(
        f"\n[PLUGIN EXECUTED] "
        f"{plugin_name}.{function_name}"
    )

    await next(context)

    print(
        f"[PLUGIN COMPLETED] "
        f"{plugin_name}.{function_name}"
    )


def register_function_tracker(kernel):
    """Register the function execution tracker."""

    kernel.add_filter(
        FilterTypes.FUNCTION_INVOCATION,
        track_function_invocation
    )
