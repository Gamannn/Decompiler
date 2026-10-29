pragma solidity ^0.4.24;

library SafeMath {

	function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
		if (a == 0) {
			return 0;
		}
		c = a * b;
		assert(c / a == b);
		return c;
	}

	function div(uint256 a, uint256 b) internal pure returns (uint256) {

		return a / b;
	}

	function sub(uint256 a, uint256 b) internal pure returns (uint256) {
		assert(b <= a);
		return a - b;
	}

	function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
		c = a + b;
		assert(c >= a);
		return c;
	}
}

contract OmegaEngine {
    event Spin(address, uint256);
    uint256 public displacement;
    function omegaPerSecond() internal { }
    uint256 public omega;
    address public owner;
    uint constant private MAX_PRO_RATE = 1000000000000000000;
    uint constant private MIN_RETRO_RATE = 1000000000000000000;
    int constant private MAX_PRO_AMOUNT = 1000000000000000000000000000;
    int constant private MIN_RETRO_AMOUNT = -1000000000000000000000000000;
    uint constant private MAX_DELTA_TIME = 1 hours;
    uint constant private MIN_DELTA_TIME = 1 minutes;
    uint constant private MAX_OMEGA_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_ETHER = 1000000000000000000;
    uint constant private MAX_DECAY_RATE = 1000000000000000000;
    uint constant private MIN_DECAY_RATE = 1000000000000000000;
    uint constant private MAX_WITHDRAW = 1000000000000000000000000000;
    uint constant private MIN_WITHDRAW = 0;
    uint constant private MAX_SPIN = 1000000000000000000000000000;
    uint constant private MIN_SPIN = -1000000000000000000000000000;
    uint constant private MAX_LARGEST_PRO = 1000000000000000000000000000;
    uint constant private MIN_LARGEST_PRO = 0;
    uint constant private MAX_LARGEST_RETRO = 1000000000000000000000000000;
    uint constant private MIN_LARGEST_RETRO = 0;
    uint constant private MAX_OMEGA = 1000000000000000000;
    uint constant private MIN_OMEGA = 0;
    uint constant private MAX_VELOCITY = 1000000000000000000;
    uint constant private MIN_VELOCITY = 0;
    uint constant private MAX_DISPLACEMENT = 1000000000000000000;
    uint constant private MIN_DISPLACEMENT = 0;
    uint constant private MAX_LAST_UPDATE = now;
    uint constant private MIN_LAST_UPDATE = 0;
    uint constant private MAX_OMEGA_PER_SECOND = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_SECOND = 0;
    uint constant private MAX_OMEGA_PER_DAY = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_DAY = 0;
    uint constant private MAX_OMEGA_PER_MONTH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_MONTH = 0;
    uint constant private MAX_OMEGA_PER_YEAR = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_YEAR = 0;
    uint constant private MAX_OMEGA_PER_HOUR = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_HOUR = 0;
    uint constant private MAX_OMEGA_PER_MINUTE = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_MINUTE = 0;
    uint constant private MAX_OMEGA_PER_SECOND_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_SECOND_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_DAY_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_DAY_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_MONTH_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_MONTH_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_YEAR_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_YEAR_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_HOUR_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_HOUR_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_MINUTE_PER_ETHER = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_MINUTE_PER_ETHER = 0;
    uint constant private MAX_OMEGA_PER_SECOND_PER_ETH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_SECOND_PER_ETH = 0;
    uint constant private MAX_OMEGA_PER_DAY_PER_ETH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_DAY_PER_ETH = 0;
    uint constant private MAX_OMEGA_PER_MONTH_PER_ETH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_MONTH_PER_ETH = 0;
    uint constant private MAX_OMEGA_PER_YEAR_PER_ETH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_YEAR_PER_ETH = 0;
    uint constant private MAX_OMEGA_PER_HOUR_PER_ETH = 1000000000000000000;
    uint constant private MIN_OMEGA_PER_HOUR_PER_ETH = 0;

    function withdraw(uint amount) public {
        require(msg.sender == owner);

        owner.transfer(amount);
    }
    function largestPro()
        external
        view
        returns (int)
    {
        return largestPro_;
    }
    function getCurrentVelocity()
        external
        view
        returns (int)
    {
        if (omega == 0) {
            return omegaPerEther;
        } else if (omegaPerEther == 0) {
            return 0;
        } else {
            int velocity = omega + ((getDeltaTime() * omegaPerEther) / 1 ether);
            if (!(velocity >= 0 && velocity <= MAX_VELOCITY)) {
                return 0;
            }
            return velocity;
        }
    }
    function getDeltaTime()
        private
        view
        returns (uint)
    {
        return now - lastUpdate;
    }
    function deltaTime() external view returns (uint) {
    	return block.timestamp - lastUpdate;
    }
    function getCurrentDisplacement() public view returns (int) {
    	int _deltaTime = getDeltaTime();
    	uint _decayRate = decayRate();

    	if (_decayRate == 0) {
    		return int(SafeMath.add(_deltaTime, velocity()));
    	} else {
    		uint _omegaPerSecond = omegaPerEther() / _decayRate;
    		uint _velocity = SafeMath.div(velocity(), _decayRate);

    		if (int(_omegaPerSecond) < 0 || _omegaPerSecond > _velocity) {
    			return int(SafeMath.add(_velocity, _omegaPerSecond));
    		} else {
    			return int(SafeMath.add(_velocity, SafeMath.div(SafeMath.mul(_velocity, _omegaPerSecond), 2)));
    		}
    	}
    }
    function withdrawAll() external {
    	require(msg.sender == owner);
    	withdraw(address(this).balance);
    }
    function decayRate()
        external
        view
        returns (uint)
    {
        return _decayRate;
    }
    function lastUpdate() public view returns (uint) { return last_update; }
    function transferOwnership(address newOwner) external {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function omegaPerEther() public view returns (uint) {
    	return omegaPerEther_;
    }
    function spin(int _proOrRetro) external payable {

        require(_proOrRetro == 1 || _proOrRetro == -1);

        int proOrRetroAmount = (_proOrRetro * msg.value * omegaPerSecond()) / 1 ether;

        velocity += proOrRetroAmount;

        displacement = getCurrentDisplacement();

        if(displacement < 0) {
            displacement = 0;
        }

        emit Spin(msg.sender, _proOrRetro);

        lastUpdate = now;
    }
    function largestRetro()
        external
        view
        returns (int)
    {
        return largestRetro_;
    }
}

