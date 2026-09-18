pragma solidity ^0.4.18;

contract TieredToken {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 _totalSupply;
    uint256[] _balances;
    uint256[] _allowed;
    uint256 _submitted;
    uint256 public tier;
    uint256 public endTime;
    string public name;
    uint8 public decimals;
    string public symbol;
    bool public swap;
    bool public wait;
    bool public extended;
    uint256 public submitted;
    uint256 public endTime;
    uint256 public leftInTier;
    uint256 public balanceMinusFeesOutstanding;
    uint256 public payRate;
    uint256 public balanceOfFeesOwed;
    uint256 public balanceOfFeesPaid;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public owner;
    address public foundation;
    address public dev;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

      uint256 allowance = allowance[_from][msg.sender];
      require(_balances[_from] >= _value && allowance >= _value);

      _balances[_to] += _value;
      _balances[_from] -= _value;
      if (allowance < MAX_UINT256) {
        allowance -= _value;
        allowance[_from][msg.sender] = allowance;
      }
      Transfer(_from, _to, _value);
      return true;
    }
    function payFees() public {

      updateState();

      uint256 feesToPay = (balanceMinusFeesOutstanding - balanceOfFeesPaid) * 1530 / 10000;

      balanceOfFeesOwed += feesToPay;
      balanceOfFeesPaid = balanceMinusFeesOutstanding;

      if (balanceOfFeesOwed > 0) {
        foundation.transfer(balanceOfFeesOwed / 3);
        dev.transfer(balanceOfFeesOwed / 3);
        owner.transfer(balanceOfFeesOwed / 3);
      }

    }
    function updateState() internal {

      if (!wait && !swap && now >= endTime) {

        if (extended) {

          endTime += 1 weeks;
          wait = true;

        } else {

          endTime = submitted + 1 years;
          swap = true;

        }

      }

      if (swap && now >= endTime) {

        endTime = submitted + 2 years;
        wait = true;

      }

      if (wait && now >= endTime) {

        endTime = submitted + 3 years;
        wait = false;
        swap = false;

      }

      leftInTier = endTime - now;

      balanceMinusFeesOutstanding = balanceOf[owner] + balanceOf[foundation] + balanceOf[dev];

    }
    function changeFoundation (address newFoundation) external onlyOwner {
      foundation = newFoundation;
    }
    function changeDev (address newDev) public onlyOwner {
        dev = newDev;
    }
    function changeOwner (address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function currentTier () view public returns(uint256) {
    	if(endTime == 1704000000){
    		return(10);
    	}
    	else{
    		return(tier + 1);
    	}
    }
}

// dropped 2 malformed fragment(s) from the model output
