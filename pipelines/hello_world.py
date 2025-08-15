"""Defines a simple pipeline that runs on Kubeflow."""

from kfp import dsl
from typing import Dict

from components.hello_world.prebuilt.v2_0_0 import component as hello_world_component

@dsl.pipeline(
    name="hello_world",
    description="Prints 'Hello ${ config.name }!' in a custom component."
)
def hello_world_pipeline(config: Dict):
    """A simple hello world pipeline."""
    hello_world_task = hello_world_component(config=config)

    # TODO: Create your pipeline by connecting 
    # inputs and outputs between different tasks
    # For example:
    # other_task = component(
    #     config=config,
    #     data=hello_world_task.outputs["string"],
    # )
