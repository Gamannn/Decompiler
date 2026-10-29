pragma solidity ^0.4.24;

contract PrimeNumberGame {
    mapping(uint256 => bool) public isStillPrime;
    event FactorFound(uint indexed primeFactor);

    function deposit(uint _number) payable external {
        isStillPrime[_number] += msg.value;
    }
    function factor(uint _n, uint _m) external payable {
        require(msg.value == 0);
        require(_n > 1 && _m > 1);

        uint divisor = mulmod(_n, _m, _n * _m);
        if(divisor != _n){
            revert("SafeMath: multiplication overflow");
        }

        uint primeFactor = mulmod(_n, _m, _n * _m / _n);
        isStillPrime[primeFactor] = false;
        msg.sender.transfer(primeFactor);
        emit FactorFound(primeFactor);
    }
    function mulmod(uint x, uint y, uint p) pure internal returns (uint z) {
        assembly {
            let temp := mload(0x40)
            mstore(temp, x)
            mstore(add(temp, 0x20), y)
            mstore(add(temp, 0x40), p)
            if iszero(modexp(temp, temp, add(temp, 0x60), temp)) {
                mstore(0x0, 0)
            } else {
                mstore(0x0, mload(temp))
            }
            z := mload(0x0)
        }
    }
}

