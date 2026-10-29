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


    function withdraw(uint amount) external {
    	require(msg.sender == owner);
    	owner.transfer(amount);
    }
    function getCurrentVelocity()
        external
        view
        returns (int)
    {
        return _getCurrentVelocity();
    }
    function deltaTime()
        external
        view
        returns (uint)
    {
        return _deltaTime();
    }
    function _getCurrentVelocity()
        internal
        view
        returns (int)
    {

        if (omega == 0) {
            return omegaPerEther;
        } else {

            if (omegaPerEther == 0) {
                return 0;
            }

            int velocity = omega + (_deltaTime() * omegaPerEther);

            if ((velocity < 0 && omega > 0) || (velocity > 0 && omega < 0)) {
                return 0;
            }
            return velocity;
        }
    }
    function _deltaTime()
        internal
        view
        returns (uint)
    {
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
    function getDeltaTime() private view returns (int) {
    	return int(now) - int(lastUpdate());
    }
    function withdrawAll() external {
    	require(msg.sender == owner);
    	withdraw(address(this).balance);
    }
    function transferOwnership(address newOwner) external {
    	require(msg.sender == owner);
    	owner = newOwner;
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
