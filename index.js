const HAP_PATH = "/var/lib/homebridge/node_modules/@homebridge/node_modules/hap-nodejs";
const { Service, Characteristic } = require(HAP_PATH);
const {
  AccessCodeManagement,
  AccessCodeManagementEvent
} = require(HAP_PATH + "/dist/lib/lock/AccessCodeManagement.js");
module.exports = (api) => {
  api.registerAccessory(
    "homebridge-yale-access-test",
    "YaleAccessTest",
    YaleAccessTest
  );
};
class YaleAccessTest {
  constructor(log, config, api) {
    this.log = log;
    this.lockService = new Service.LockMechanism("Yale Access Test");
    this.lockService
      .getCharacteristic(Characteristic.LockCurrentState)
      .onGet(() => Characteristic.LockCurrentState.SECURED);
    this.lockService
      .getCharacteristic(Characteristic.LockTargetState)
      .onGet(() => Characteristic.LockTargetState.SECURED)
      .onSet(() => {
        this.log.info("TEST ONLY: lock command received - real Yale lock NOT operated.");
      });
    this.accessCodes = new AccessCodeManagement({
      minimumLength: 4,
      maximumLength: 8,
      maximumAccessCodes: 16,
      accessCodes: []
    });
    this.accessCodes.on(
      AccessCodeManagementEvent.ACCESS_CODES_UPDATED,
      (codes) => {
        this.log.info(
          "TEST ONLY: HomeKit changed virtual access codes. Real Yale codes NOT changed."
        );
        this.log.info("Virtual codes stored: %s", codes.length);
      }
    );
    this.log.info("Yale Access Test loaded - NO connection to real Yale locks.");
  }
  getServices() {
    return [
      this.lockService,
      this.accessCodes.getService()
    ];
  }
}
