pragma solidity ^0.4.24;

contract FlightSuretyData {
    address private contractOwner;
    mapping(address => uint) private creditLedger;
    mapping(address => bool) private authorizedCallers;
    mapping(bytes32 => Insurance[]) private insurances;
    mapping(bytes32 => Status) private statuses;
    event EventLog(string message);
    enum Status { Open, Closed }
    struct Insurance {
        uint amount;
        uint32 timestamp;
        uint32 duration;
        bytes32 flightKey;
        uint8 status;
    }
    modifier requireAuthorizedCaller() {
        require(authorizedCallers[msg.sender]);
        _;
    }

    function updateFlightStatus(bytes32 flightKey, uint timestamp) external requireAuthorizedCaller {
        for(uint i=0; i<insurances[flightKey].length; i++) {
            if(insurances[flightKey][i].status == 0 && insurances[flightKey][i].timestamp <= timestamp) {
                insurances[flightKey][i].status = 2;
                emit EventLog("EventLog: Insurance resolved");
            }
        }
    }
    function getInsurancesCount(bytes32 flightKey) external view returns(uint count) {
        if (msg.sender == contractOwner) {
            return insurances[flightKey].length;
        } else {
            return 0;
        }
    }
    function manualInsuranceResolution(
        bytes32 flightKey,
        uint8 status,
        bytes32 insuranceId
    ) external requireAuthorizedCaller {
        for(uint i=0; i<insurances[flightKey].length; i++) {
            if(insurances[flightKey][i].id == insuranceId && insurances[flightKey][i].status == 0) {
                insurances[flightKey][i].status = status;
                emit EventLog("Manual resolution of insurance");
            }
        }
    }
    function getInsurance(bytes32 key, uint index) external view returns(uint amount, uint32 timestamp, uint32 duration, bytes32 flightKey, uint8 status) {
        if(msg.sender == contractOwner) {
            Insurance memory insurance = insurances[key][index];
            return (
                insurance.amount,
                insurance.timestamp,
                insurance.duration,
                insurance.flightKey,
                insurance.status
            );
        } else {
            return (0, 0, 0, 0, 0);
        }
    }
    function addNewInsurance(
        bytes32 flightKey,
        uint amount,
        uint32 timestamp,
        uint32 duration,
        address passengerAddress
    ) external requireAuthorizedCaller {
        Insurance memory insurance = Insurance(amount, timestamp, duration, flightKey, 0);
        insurances[passengerAddress].push(insurance);

        emit EventLog("addNewInsurance", passengerAddress, timestamp, amount, flightKey);
    }
}

