"""UI setup for the local-only Yale Access Demo."""

from homeassistant import config_entries
from homeassistant.core import callback

from .const import DOMAIN


class YaleAccessDemoConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Configure one fixed synthetic demo instance."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Add the local demo without asking for credentials or network access."""
        if user_input is not None:
            await self.async_set_unique_id("fixed_demo")
            self._abort_if_unique_id_configured()
            return self.async_create_entry(title="Yale Access Demo", data={})

        return self.async_show_form(step_id="user", data_schema=config_entries.vol.Schema({}))
