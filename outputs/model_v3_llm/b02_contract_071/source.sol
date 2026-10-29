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

contract Token {
    using SafeMath for uint256;
    address payable public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 private constant MAX_UINT256 = 2**256 - 1;
    uint256 public _totalSupply;
    uint256 public currentSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        uint256 allowance = allowed[_from][msg.sender];
        require(balances[_from] >= _value && allowance >= _value);
        require(_value > 0);
        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);
        uint256 tokenAmount = weiToTokens(msg.value);
        uint256 checkedSupply = currentSupply.add(tokenAmount);
        require(checkedSupply <= _totalSupply, "Exceeds max supply");
        assert(tokenAmount > 0);
        emit Transfer(address(0), msg.sender, tokenAmount);
        balances[msg.sender] = balances[msg.sender].add(tokenAmount);
        currentSupply = currentSupply.add(tokenAmount);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if (currentSupply == 0 || weiDeposited == 0){
            return _wei;
        }else{
            if (weiDeposited == 0 || currentSupply == 0){
                return 0;
            }else{
                if (_wei == 0){
                    return 0;
                }else{
                    return (_wei.mul(currentSupply)).div(weiDeposited);
                }
            }
        }
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function tokensToWei(uint256 _tokens) public view returns (uint256) {
        if (_tokens == 0 || weiDeposited == 0 || currentSupply == 0) {
            return 0;
        } else {
            return weiDeposited.mul(_tokens).div(currentSupply).sub(weiDeposited.div(50));
        }
    }
    function purchaseEth(uint256 _tokens) public {
        require(_tokens > 0);
        uint256 ethAmount = weiToTokens(_tokens);
        require(ethAmount > 0);
        emit Transfer(msg.sender, address(0), _tokens);
        balances[msg.sender] = balances[msg.sender].sub(_tokens);
        currentSupply = currentSupply.sub(_tokens);
        msg.sender.transfer(ethAmount);
        weiDeposited = weiDeposited.add(ethAmount);
    }
    function _currentSupply() public view returns (uint256) {
        return currentSupply;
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
        sellTokens(balanceOf(msg.sender));
    }
    function sellTokens(uint256 amount) private {
        require(amount > 0);
        uint256 tokenPrice = weiToTokens(1 ether);
        require(tokenPrice > 0);
        emit Transfer(msg.sender, address(0), amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(tokenPrice.mul(amount));
        weiDeposited = weiDeposited.sub(tokenPrice.mul(amount));
    }
}

// dropped 1 malformed fragment(s) from the model output