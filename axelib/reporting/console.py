"""Rich terminal output — shared console and device renderer."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING

from rich.console import Console
from rich.table import Table

if TYPE_CHECKING:
    from axelib.models.device import DeviceInfo

console = Console()


def render_devices(
    devices: list[DeviceInfo],
    output_format: str = "table",
    extra_columns: list[tuple[str, str]] | None = None,
) -> None:
    """Render discovered devices in the specified format.

    Args:
        devices: List of DeviceInfo objects to render.
        output_format: "table", "json", or "csv".
        extra_columns: Optional list of (column_name, attribute_name) for tool-specific fields.
    """
    if output_format == "json":
        data = [d.model_dump(mode="json") for d in devices]
        console.print_json(json.dumps(data))
        return

    if output_format == "csv":
        header = "ip,model,type,serial,firmware,soc"
        if extra_columns:
            header += "," + ",".join(name for name, _ in extra_columns)
        console.print(header)
        for d in devices:
            csv_row = (
                f"{d.address},{d.model},{d.device_type},{d.serial},"
                f"{d.firmware},{d.soc}"
            )
            if extra_columns:
                for _, attr in extra_columns:
                    csv_row += f",{getattr(d, attr, '')}"
            console.print(csv_row)
        return

    # Default: rich table
    table = Table(title="Discovered Axis Devices", show_lines=True)
    table.add_column("IP", style="cyan", no_wrap=True)
    table.add_column("Model", style="bold")
    table.add_column("Type", style="green")
    table.add_column("Serial")
    table.add_column("Firmware")
    table.add_column("SoC")

    if extra_columns:
        for name, _ in extra_columns:
            table.add_column(name, justify="center")

    for d in devices:
        row: list[str] = [d.address, d.model, d.device_type.value, d.serial, d.firmware, d.soc]
        if extra_columns:
            for _, attr in extra_columns:
                val = getattr(d, attr, "")
                if isinstance(val, bool):
                    row.append("[green]✓[/green]" if val else "[dim]—[/dim]")
                else:
                    row.append(str(val))
        table.add_row(*row)

    console.print(table)
    console.print(f"\n[bold]{len(devices)}[/bold] device(s) found.")
