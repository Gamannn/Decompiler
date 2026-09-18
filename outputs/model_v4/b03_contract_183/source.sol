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

contract SofinIco {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public multiSigWallet;
    string constant public NAME = "Sofin ICO";
    string constant public SYMBOL = "SOFIN";
    uint256 constant public DECIMALS = 18;
    uint256 constant public TOKEN_CREATION_CAP = 100000000 * (10 ** DECIMALS);
    bool public active = false;
    uint256 public oneTokenInWei = 0.001 ether;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner());
      _;
    }
    modifier onlyActive() {
      require(active);
      _;
    }
    modifier onlyInactive() {
      require(!active);
      _;
    }

    function () external payable onlyActive {
      require(msg.value > 0);

      uint256 tokens = msg.value.mul(DECIMALS).div(oneTokenInWei);

      require(totalSupply.add(tokens) < TOKEN_CREATION_CAP);

      balances[msg.sender] += tokens;
      totalSupply = totalSupply.add(tokens);

      Transfer(this, msg.sender, tokens);
      emitTransferLog(msg.sender, 0, msg.sender, tokens);
      emitPurchaseLog(msg.sender, msg.sender, msg.value, tokens);
    }
    function emitTransferLog(address _from, uint256 _value, address _to, uint256 _tokens) internal {
      Transfer(_from, _to, _tokens);
    }
    function emitPurchaseLog(address _buyer, address _seller, uint256 _ether, uint256 _tokens) internal {
      Purchase(_buyer, _seller, _ether, _tokens);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
      require(_to != address(0));
      var _allowance = allowed[_from][msg.sender];

      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      allowed[_from][msg.sender] = _allowance.sub(_value);
      Transfer(_from, _to, _value);
      return true;
    }
    function withdraw() external onlyOwner {
      multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _value) public {
      require(_value > 0);
      address burner = msg.sender;
      balances[burner] = balances[burner].sub(_value);
      totalSupply = totalSupply.sub(_value);
      Burn(burner, _value);
    }
    function finalize() external onlyOwner {
      active = false;
      Finalized();
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
      uint oldValue = allowed[msg.sender][_spender];
      if (_subtractedValue > oldValue) {
        allowed[msg.sender][_spender] = 0;
      } else {
        allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
      }
      Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
      return balances[_owner];
    }
    function owner() public view returns (address) {
      return multiSigWallet;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
      require(_to != address(0));
      balances[msg.sender] = balances[msg.sender].sub(_value);
      balances[_to] = balances[_to].add(_value);
      Transfer(msg.sender, _to, _value);
      return true;
    }
    function setTokenPriceInWei(uint256 newTokenPriceInWei) external onlyOwner {
      oneTokenInWei = newTokenPriceInWei;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
      allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
      Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function allowance(address _owner, address _spender) view public returns (uint256) {
      return allowed[_owner][_spender];
    }
    function mintTokens(address target, uint256 amount) external onlyOwner {
      uint256 newTotalSupply = totalSupply.add(amount.mul(10 ** DECIMALS));
      require(newTotalSupply < TOKEN_CREATION_CAP);

      balances[target] += amount.mul(10 ** DECIMALS);
      totalSupply = newTotalSupply;

      emit Transfer(address(0), target, amount.mul(10 ** DECIMALS));
      emit Transfer(address(0), 0x0, amount.mul(10 ** DECIMALS));
    }
}
