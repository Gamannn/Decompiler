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

contract PrimeNumberGame {
    mapping(uint256 => bool) public isStillPrime;

    function deposit(uint _number) payable public {
        isStillPrime[_number] += msg.value;
    }
    function factor(uint _n, uint _m) public payable {
        require(_n > 1);
        require(_m > 1);

        uint result = SafeMath.mul(_n,_m);
        isStillPrime[result] = false;
        msg.sender.transfer(result);
        emit Factorized(_n, _m, result);
    }
}

