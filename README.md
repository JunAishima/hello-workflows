# hello-workflows

This is a simplified workflows repo designed to print out a message when a
deployment is run, and in particular to test the Prefect relay system without
exercising the worker host unnecessarily. The names of the workflow file and
flow match production, so that the entrypoint does not need to be changed from
production. Using this repo only requires installing the deployment file
`prefect.yaml` here, where the workspace must be set to the desired workspace
(via `pixi run prefect cloud workspace set`), and deployment name must be edited
in `prefect.yaml`.
