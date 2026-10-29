pragma solidity ^0.4.18;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract RandomNumberGenerator {
    address public master;
    mapping (uint => mapping (uint => uint)) public getResult;
    bool public paused = false;
    event Paused(bool status);
    modifier onlyMaster {
        require(msg.sender == master);
        _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused {
      require(paused);
      _;
    }

    function unpause() external whenPaused onlyMaster {
      paused = false;
    }
    function pause() external whenNotPaused onlyMaster {
      paused = true;
    }
    function makeRandomResult(
        uint min,
        uint max,
        int seedA,
        int seedB
    ) external onlyMaster returns (bool success){
        require(min > 0);
        require(max > 0);
        require(seedA >= 0);
        require(max > 0);

        require(getResult[min][max] <= 0);
        require(max <= 100000);

        getResult[min][max] = SafeMath.add(SafeMath.add(SafeMath.add(block.timestamp, difficulty), seedA), seedB) % max;
        return true;
    }
}

