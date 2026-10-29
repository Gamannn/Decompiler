pragma solidity ^0.4.11;

contract OmegaWheel {
    address public owner;
    uint constant private MAX_TIME_STEP = 1 days;
    uint constant private MIN_TIME_STEP = 1 hours;
    int constant private MIN_ANGULAR_ACCELERATION = -1000000000000000000;
    int constant private MAX_ANGULAR_ACCELERATION = 1000000000000000000;
    uint constant private MIN_ANGULAR_VELOCITY = 100000000000000000;
    uint constant private MAX_ANGULAR_VELOCITY = 1000000000000000000;
    uint constant private MIN_DISPLACEMENT = 1 finney;
    uint constant private MAX_PRO_RATE = 1 ether / 1000000000000000000;
    uint constant private MAX_RETRO_RATE = 1 ether / 1000000000000000000;
    uint constant private MAX_DECAY_RATE = 1 ether / 1000000000000000000;
    uint constant private MIN_OMEGA_PER_ETHER = 1 wei / 1000000000000000000;
    uint constant private MAX_OMEGA_PER_ETHER = 1 ether / 1000000000000000000;
    uint constant private MIN_WITHDRAW_AMOUNT = 1 finney;
    uint private _lastUpdate;
    int private _currentVelocity;
    uint private _largestPro;
    uint private _largestRetro;
    uint private _decayRate;
    uint private _omegaPerEther;
    uint private _deltaTime;
    uint public largestPro;
    event Spin(
        int angularAcceleration,
        uint timeStep,
        uint newLargestPro,
        uint newLargestRetro
    );
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }

    function withdraw(uint amount) external onlyOwner {
        owner.transfer(amount);
    }
    function getCurrentVelocity() public returns (int) {
        if (_decayRate == 0) {
            return _currentVelocity;
        } else if (_currentVelocity == 0) {
            return 0;
        } else {
            int velocityDelta = int(_decayRate * deltaTime()) * 1000000000000000000;
            bool overflow = false;
            if (_currentVelocity > 0 && velocityDelta < 0) {
                overflow = true;
            } else if (_currentVelocity < 0 && velocityDelta > 0) {
                overflow = true;
            }

            if (overflow) {
                return 0;
            } else {
                return _currentVelocity + velocityDelta;
            }
        }
    }
    function deltaTime() public returns (uint) {
        return block.timestamp - _lastUpdate;
    }
    function getCurrentDisplacement() public returns (uint) {
        if (_decayRate == 0) {
            return _largestPro + _largestRetro;
        } else {
            int displacementDelta = int(deltaTime()) * _currentVelocity / 2;
            bool overflow = false;
            if (_currentVelocity > 0 && displacementDelta < 0) {
                overflow = true;
            } else if (_currentVelocity < 0 && displacementDelta > 0) {
                overflow = true;
            }

            if (overflow) {
                return 0;
            } else {
                return _largestPro + _largestRetro + uint(displacementDelta);
            }
        }
    }
    function withdrawAll() external onlyOwner {
        withdraw(this.balance);
    }
    function decayRate()
    external
    constant
    returns (uint)
    {
        return _decayRate;
    }
    function lastUpdate()
    external
    constant
    returns (uint)
    {
        return _lastUpdate;
    }
    function transferOwnership(address newOwner)
    onlyOwner
    public
    {
        owner = newOwner;
    }
    function omegaPerEther()
    external
    constant
    returns (uint)
    {
        return _omegaPerEther;
    }
    function spin(int angularAcceleration) payable {

        require(angularAcceleration == 1 || angularAcceleration == -1);

        _currentVelocity += angularAcceleration * msg.value * _omegaPerEther / 1 ether;

        _currentVelocity = getCurrentVelocity();

        if (_currentVelocity < 0) {
            _currentVelocity = 0;
        }

        Spin(msg.sender, angularAcceleration, msg.value, 0);

        _lastUpdate = now;
    }
    function largestRetro() external constant returns (uint) {
        return _largestRetro;
    }
}

