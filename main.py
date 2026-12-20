import asyncio
from datetime import datetime

import config
import sensor
from meross import MerossPlug
from logger import (
    controller_logger,
    console_logger,
    error_logger,
    log_temperature,
) 


async def main():

    console_logger.info("Wine Controller Started")
    controller_logger.info("Wine Controller Started")

    heater = MerossPlug()

    await heater.connect()

    heater_on = False

    heater_on_temp = (
        config.TARGET_TEMPERATURE - config.HYSTERESIS
    )

    heater_off_temp = (
        config.TARGET_TEMPERATURE + config.HYSTERESIS
    )

    console_logger.info("")
    console_logger.info(f"Target Temperature : {config.TARGET_TEMPERATURE:.1f} °C")
    console_logger.info(f"Heater ON below    : {heater_on_temp:.1f} °C")
    console_logger.info(f"Heater OFF above   : {heater_off_temp:.1f} °C")
    console_logger.info("")

    try:

        while True:

            temperature = sensor.read_temperature()

            now = datetime.now().strftime("%H:%M:%S")

            # Log every temperature reading to the file
            controller_logger.info(
                f"{now} | {temperature:.2f} °C | Heater {'ON' if heater_on else 'OFF'}"
            )

            #
            # Turn heater ON
            #
            if (not heater_on) and (temperature <= heater_on_temp):

                console_logger.info(
                    f"{now} | Temperature {temperature:.2f}°C - Turning heater ON"
                )

                controller_logger.info("Turning heater ON")

                await heater.turn_on()

                heater_on = True

            #
            # Turn heater OFF
            #
            elif heater_on and (temperature >= heater_off_temp):

                console_logger.info(
                    f"{now} | Temperature {temperature:.2f}°C - Turning heater OFF"
                )

                controller_logger.info("Turning heater OFF")

                await heater.turn_off()

                heater_on = False

            await asyncio.sleep(config.READ_INTERVAL)

    except KeyboardInterrupt:

        console_logger.info("Stopping Wine Controller...")
        controller_logger.info("Stopping Wine Controller...")

    except Exception as ex:

        console_logger.error(f"Unexpected error: {ex}")
        error_logger.exception("Unexpected error")

    finally:

        if heater_on:
            await heater.turn_off()

        await heater.disconnect()

        console_logger.info("Disconnected from Meross.")
        controller_logger.info("Disconnected from Meross.")


if __name__ == "__main__":
    asyncio.run(main())