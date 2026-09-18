pragma solidity ^0.5.0;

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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes memory _extraData) external; }

contract PEG {
    address payable public owner;
    address payable public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    uint256 private _previousTotalSupply;
    uint256 public getPEG;
    uint256 public getOraclePriceETH_USD;
    uint256 public getNextPriceAdjustmentTime;
    uint256[2] public getPoolBalances;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    bool private rentrancyGuard = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier nonReentrant() {
      require(!rentrancyGuard);
      rentrancyGuard = true;
      _;
      rentrancyGuard = false;
    }

    function mint(address _investor, uint256 _invest) private returns (uint256) {
      uint256 _etherPoolBalance = address(this).balance;
      uint256 _PEGminted = SafeMath.mul(_invest, getPEG);
      uint256 _PEGmintedUSD = SafeMath.div(_PEGminted, _etherPoolBalance);

      balances[address(this)] = SafeMath.sub(balances[address(this)], _PEGmintedUSD);
      balances[msg.sender] = SafeMath.add(balances[msg.sender], _PEGmintedUSD);

      emit Transfer(msg.sender, address(this), _PEGmintedUSD);
      emit Approval(address(this), _investor, _PEGmintedUSD);

      if(now < getNextPriceAdjustmentTime){
        return _PEGmintedUSD;
      }else{
        updatePrice();
        return _PEGmintedUSD;
      }
    }
    function updatePrice() private {
      uint256 _newPEG = calculateNewPEG(getOraclePriceETH_USD);
      getPEG = _newPEG;

      uint256 _newgetPEG = calculateNewgetPEG(getOraclePriceETH_USD);
      getPEG = _newgetPEG;

      getNextPriceAdjustmentTime = now + 1 days;

      uint256 _etherPoolBalance = address(this).balance;
      uint256 _PEGminted = SafeMath.mul(_etherPoolBalance, getPEG);
      uint256 _PEGmintedUSD = SafeMath.div(_PEGminted, _etherPoolBalance);

      balances[address(this)] = SafeMath.sub(balances[address(this)], _PEGmintedUSD);

      uint256 _poolValue = getPoolBalances[0];
      uint256 _PEGinPool = getPoolBalances[1];

      uint256 _PEGtoAdd = SafeMath.sub(_PEGmintedUSD, _PEGinPool);
      uint256 _ETHtoAdd = _etherPoolBalance;

      uint256 _PEGtoRemove = SafeMath.sub(_PEGinPool, _PEGmintedUSD);
      uint256 _ETHtoRemove = SafeMath.div(SafeMath.mul(_PEGtoRemove, _poolValue), _PEGinPool);

      getPoolBalances[0] = _poolValue + _ETHtoAdd;
      getPoolBalances[1] = _PEGmintedUSD;

      balances[address(this)] = SafeMath.add(balances[address(this)], _PEGtoAdd);
      balances[msg.sender] = SafeMath.sub(balances[msg.sender], _PEGtoRemove);

      emit Transfer(address(this), msg.sender, _PEGtoRemove);
      emit Approval(address(this), msg.sender, _PEGtoAdd);

      if(_PEGtoAdd > 0){
        emit Mint(address(this), _PEGtoAdd);
      }

      if(_PEGtoRemove > 0){
        emit Burn(address(this), _PEGtoRemove);
      }
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return assembly {
            let length := extcodesize(address(this))

            let ptr := mload(0x40)
            extcodecopy(address(this), ptr, 0, length)

            return(ptr, length)
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
      require(_to != address(0) && _to != address(this));
      balances[_from] = sub(balances[_from], _value);
      allowed[_from][msg.sender] = sub(allowed[_from][msg.sender], _value);
      balances[_to] = add(balances[_to], _value);
      emit Transfer(_from, _to, _value);
      return true;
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
    function burn(uint256 _value) public returns (bool) {
      totalSupply = sub(totalSupply, _value);
      balances[msg.sender] = sub(balances[msg.sender], _value);
      emit Transfer(msg.sender, address(0), _value);
      return true;
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function acceptOwnership() public {
      require(msg.sender == newOwner);
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      newOwner = address(0);
    }
    function inflateEtherPool() public view returns(bool){
        return false;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, address(this), _extraData);
            return true;
        }
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public returns (bool success) {
        require(msg.sender == owner);
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) view public returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address payable _newOwner) public {
      require(msg.sender == owner);
      newOwner = _newOwner;
    }
}

// dropped 5 malformed fragment(s) from the model output
