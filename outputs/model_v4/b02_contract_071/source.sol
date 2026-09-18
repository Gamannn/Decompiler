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

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes calldata _extraData) external; }

contract EtherToken {
    using SafeMath for uint256;
    address payable public owner;
    string public name = "Ether Token";
    string public symbol = "ETHR";
    uint8 public decimals = 18;
    uint256 constant MAX_UINT = 2**256 - 1;
    uint256 public _totalSupply;
    uint256 public currentSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        uint256 allowance = allowance[_from][msg.sender];
        require(balanceOf[_from] >= _value && allowance >= _value && _value > 0);
        require(_to != address(0x0));
        require(_from != address(0x0));

        uint256 tokens = weiToTokens(_value);
        uint256 fees = tokens.mul(30).div(1000);
        uint256 taxedTokens = tokens.sub(fees);

        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        balanceOf[_from] = balanceOf[_from].sub(tokens);
        balanceOf[_to] = balanceOf[_to].add(taxedTokens);
        balanceOf[owner] = balanceOf[owner].add(fees);

        emit Transfer(_from, _to, taxedTokens);
        emit Transfer(_from, owner, fees);

        return true;
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);
        uint256 tokenAmount = weiToTokens(msg.value);
        uint256 checkedSupply = currentSupply.add(tokenAmount);
        require(checkedSupply <= _totalSupply, 'Total supply limit reached');
        emit Transfer(address(0), msg.sender, tokenAmount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokenAmount);
        currentSupply = currentSupply.add(tokenAmount);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if (_totalSupply == 0 && weiDeposited == 0) {
            return _wei;
        } else if (weiDeposited != 0 && _totalSupply != 0) {
            return _wei.mul(currentSupply).div(weiDeposited);
        } else {
            return 0;
        }
    }
    function tokensToWei(uint256 _tokens) public view returns (uint256) {
        if(_totalSupply == 0 || weiDeposited == 0){
            return 0;
        }
        uint256 _ether = _tokens.mul(weiDeposited).div(currentSupply);
        uint256 _fee = _ether.mul(50).div(10000);
        return _ether.sub(_fee);
    }
    function purchaseEth(uint256 _value) public {
        require(_value > 0);
        uint256 tokenAmount = weiToTokens(_value);
        require(tokenAmount > 0);
        emit Transfer(msg.sender, address(0), _value);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        currentSupply = currentSupply.sub(tokenAmount);
        msg.sender.transfer(tokenAmount);
        weiDeposited = weiDeposited.add(tokenAmount);
    }
    function _currentSupply() public view returns (uint256) {
        return currentSupply;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        spender.receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function sellAllTokens() public {
        sellTokens(balanceOf[msg.sender]);
    }
    function sellTokens(uint256 amount) private {
        require(amount > 0);
        uint256 tokenValue = weiToTokens(weiDeposited);
        require(tokenValue > 0);
        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(tokenValue);
        weiDeposited = weiDeposited.sub(tokenValue);
    }
}

// dropped 1 malformed fragment(s) from the model output
