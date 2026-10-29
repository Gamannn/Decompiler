pragma solidity ^0.4.10;

contract Mondo {
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "Mondo Token";
    string public constant symbol = "MND";
    uint256 public constant decimals = 18;
    uint256 private constant tokenCreationCapPreICO02 =  5000000*10**decimals;
    uint256 private constant tokenCreationCapPreICO15 =  6000000*10**decimals;
    uint256 public constant tokenCreationCap = 12500000*10**decimals;
    address public constant owner = 0x0077DA9DF6507655CDb3aB9277A347EDe759F93F;
    uint private oneTokenInWeiSale1 = 70175438596491;
    uint private oneTokenInWei1Sale2 = 526315789473684;
    uint private oneTokenInWei = 5473684210526320;
    Phase public currentPhase = Phase.PreICO1;
    enum Phase {
        PreICO1,
        PreICO2,
        ICO
    }
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event CreateMND(address indexed _to, uint256 _value);
    modifier onlyOwner {
        if(owner != msg.sender) revert();
        _;
    }

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
      if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0) {
        balances[_to] += _value;
        balances[_from] -= _value;
        allowed[_from][msg.sender] -= _value;
        Transfer(_from, _to, _value);
        return true;
      } else {
        return false;
      }
    }
    function changeTokenPrice(uint tpico1, uint tpico2, uint tpico) external onlyOwner returns (bool){
        oneTokenInWeiSale1 = tpico1;
        oneTokenInWei1Sale2 = tpico2;
        oneTokenInWei = tpico;
        return true;
    }
    function finalize() external onlyOwner returns (bool){
      owner.transfer(this.balance);
      return true;
    }
    function changePhaseToPreICO2() external onlyOwner returns (bool){
        currentPhase = Phase.PreICO2;
        return true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function changePhaseToICO() external onlyOwner returns (bool){
        currentPhase = Phase.ICO;
        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
      if (balances[msg.sender] >= _value && _value > 0) {
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
      } else {
        return false;
      }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}

