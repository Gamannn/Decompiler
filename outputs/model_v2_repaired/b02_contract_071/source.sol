pragma solidity ^0.5.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        require(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);
        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes memory _extraData) external; }

contract Token {
    using SafeMath for uint256;
    address payable public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 private _totalSupply;
    uint256 public currentSupply;
    uint256 public _currentSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_from != address(0));

        uint256 _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);
        uint256 tokens = weiToTokens(msg.value);
        uint256 newTotalSupply = currentSupply.add(tokens);
        require(newTotalSupply <= _totalSupply);
        emit Transfer(address(0), msg.sender, tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);
        currentSupply = currentSupply.add(tokens);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function _totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if ((weiDeposited == 0 && _currentSupply == 0) || weiDeposited == 0 || _currentSupply == 0 || _wei == 0) {
            return _wei;
        } else {
            return (_wei.mul(_currentSupply)).div(weiDeposited);
        }
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function tokensToWei(uint256 tokens) public view returns (uint256) {
        if(tokens == 0 || weiDeposited == 0 || currentSupply == 0){
            return 0;
        }else{
            return tokens.mul(weiDeposited).div(currentSupply).sub(100000000000000000);
        }
    }
    function purchaseEth(uint256 amount) external payable {
        require(amount > 0);
        uint256 tokenAmount = weiToTokens(amount);
        require(tokenAmount > 0);

        emit Transfer(address(0), msg.sender, 0);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(tokenAmount);
        weiDeposited = weiDeposited.add(tokenAmount);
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
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function sellAllTokens() public {
        uint256 amount = balances[msg.sender];
        sellTokens(amount);
    }
    function sellTokens(uint256 amount) internal {
        require(amount > 0);
        uint256 tokenValue = weiToTokens(weiDeposited);
        require(tokenValue > 0);

        emit Transfer(msg.sender, address(0), amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(tokenValue);
        weiDeposited = weiDeposited.sub(tokenValue);
    }
}

// dropped 1 malformed fragment(s) from the model output
