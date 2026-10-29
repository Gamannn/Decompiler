pragma solidity ^0.4.24;

contract PrimeNumberGame {
    event Factorized(uint256);
    mapping(uint256 => uint256) public isStillPrime;

    function deposit(uint256 _number) payable public {
        isStillPrime[_number] += msg.value;
    }
    function factor(uint256 _n, uint256 _k) public {
        require(_n > 1);
        require(_k > 1);

        uint256 f = safeMul(_n,_k);
        isStillPrime[f] = 0;
        msg.sender.transfer(isStillPrime[f]);
        emit Factorized(f);
    }
    function safeMul(uint256 _x, uint256 _y) internal pure returns (uint256 z) {
        if (_x == 0) {
            return 0;
        }
        require((_y == 0) || ((z = _x * _y) / _y == _x));
    }
}

