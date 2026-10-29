pragma solidity ^0.4.24;

contract FlightDelayInsure {
    address private admin;
    mapping(bytes32 => Insurance[]) insurances;
    struct Insurance {
        uint256 premium;
        uint32 flightDate;
        uint32 status;
        bytes32 txHash;
        uint8 resolution;
    }
    event NewInsurance(
        bytes32 indexed _txHash,
        uint256 _premium,
        uint32 _flightDate,
        uint32 _status,
        bytes32 _insurerAddress
    );
    event UpdateFlightStatus(
        bytes32 indexed _txHash,
        uint32 _newStatus
    );
    event ManualInsuranceResolution(
        bytes32 indexed _txHash,
        uint8 _resolution,
        bytes32 _reason
    );

    function updateFlightStatus(bytes32 _txHash, uint256 _newStatus) external payable {
        if(msg.sender == admin){
            for(uint i=0; i<insurances[_txHash].length; i++){
                if(insurances[_txHash][i].status != 0 && insurances[_txHash][i].flightDate <= _newStatus){
                    insurances[_txHash][i].status = uint32(_newStatus);
                    emit UpdateFlightStatus(_txHash, insurances[_txHash][i].status);
                }
            }
        }
    }
    function getInsurancesCount(bytes32 _txHash) external view returns (uint count) {
        if(msg.sender == admin){
            return insurances[_txHash].length;
        } else {
            return 0;
        }
    }
    function manualInsuranceResolution(bytes32 _txHash, uint8 _resolution, bytes32 _reason) external payable {
        if(msg.sender == admin){
            return;
        }

        for(uint i=0; i<insurances[_txHash].length; i++){
            if(insurances[_txHash][i].txHash == _txHash && insurances[_txHash][i].resolution == 0){

                insurances[_txHash][i].resolution = _resolution;

                emit ManualInsuranceResolution(_txHash, _resolution, _reason);
            }
        }
    }
    function getInsurance(bytes32 _txHash, uint index) view public returns (
        uint256 premium,
        uint32 flightDate,
        uint32 status,
        bytes32 insurerAddress,
        uint8 resolution
    ) {
        if(msg.sender == admin){
            return (
                insurances[_txHash][index].premium,
                insurances[_txHash][index].flightDate,
                insurances[_txHash][index].status,
                insurances[_txHash][index].txHash,
                insurances[_txHash][index].resolution
            );
        } else {
            return (0, 0, 0, 0, 0);
        }
    }
    function addNewInsurance(
        bytes32 _txHash,
        uint256 _premium,
        uint32 _flightDate,
        uint32 _status,
        bytes32 _insurerAddress
    )
    public
    {
        if(msg.sender == admin){
            Insurance memory newInsurance = Insurance({
                premium: _premium,
                flightDate: _flightDate,
                status: _status,
                txHash: _txHash,
                resolution: 0
            });

            insurances[_insurerAddress].push(newInsurance);

            emit NewInsurance(_txHash, _premium, _flightDate, _status, _insurerAddress);
        }
    }
}

