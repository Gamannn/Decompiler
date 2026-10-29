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

contract PrimeFactorizer {
    using SafeMath for uint256;
    mapping(uint256 => bool) public isStillPrime;

    function deposit(uint _number) payable public {
        isStillPrime[_number] += msg.value;
    }
    function factor(uint256 _n, uint256 _k) public payable {
        require(_n > 1);
        require(_k > 1);

        uint256 result = _factor(_n, _k);
        isStillPrime[result] = false;
        msg.sender.transfer(isStillPrime[result]);
        emit Factorized(result);
    }
    function _factor(uint256 n, uint256 k) internal pure returns (uint256) {
        if(k == 0){
            return 0;
        } else {
            return n.mul(k).div(k);
        }
    }
}

