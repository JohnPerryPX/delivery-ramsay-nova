"""Defines v2.0.0 of the hello_world component."""

from flux_pipelines.sdk.component.prebuilt import PrebuiltComponent

component = PrebuiltComponent.from_config(
    name="hello_world", 
    description="Simple Hello World Component.",
    version="2.0.0",
    image="585768152950.dkr.ecr.eu-west-2.amazonaws.com/dev-experience-poc:hello_world-2.0.0-enhancement_functional-hello-world",
    component_qualname="component.hello_world",
    input_artifacts=[],
    output_artifacts=['string']
)

