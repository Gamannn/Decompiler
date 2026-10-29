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
    event Pause();
    event Unpause();
    modifier onlyMaster() {
        require(msg.sender == master);
        _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function unpause() onlyMaster whenPaused public {
      paused = false;
    }
    function pause() onlyMaster whenNotPaused public {
      paused = true;
      Pause();
    }
    function makeRandomResult(uint min, uint max, int seedA, int seedB) external onlyMaster returns(bool success){
        require(min > 0);
        require(max > 0);
        require(seedA >= 0);
        require(max > 0);

        require(getResult[min][max] == 0);
        require(max <= 100000);

        bytes32 hash = keccak256(now, block.difficulty, SafeMath.add(seedA,seedB));

        getResult[min][max] = uint(hash) % max;

        return true;
    }
}

