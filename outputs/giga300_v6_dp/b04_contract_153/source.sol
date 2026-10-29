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

contract Decompiled {
    function() external view returns (uint);
    uint256;
    uint;
    uint256;
    function(uint) external;
    int;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;
    uint256;


    function withdraw(uint amount) external {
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
    function owner() public view returns (address) {
    	return owner;
    }
    function decayRate()
        external
        view
        returns (uint)
    {
        return _decayRate;
    }
    function lastUpdate() external view returns (uint) { return last_update; }
    function transferOwnership(address newOwner) external {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function omegaPerEther() external view returns (uint) {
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


// dropped 1 malformed fragment(s) from the model output
