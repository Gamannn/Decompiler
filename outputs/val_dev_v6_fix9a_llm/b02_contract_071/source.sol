pragma solidity ^0.5.11;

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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes calldata _extraData) external; }

contract Token {
    using SafeMath for uint256;
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public currentSupply;
    uint256 constant MAX_UINT = 2**256 - 1;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success) {
        require(balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && _value > 0);

        require(_to != address(0), "No burning allowed");
        require(_from != address(0), "Invalid address");

        uint256 fee = _value.div(10000).mul(50);
        _transfer(_from, _to, _value.sub(fee));
        _transfer(_from, address(0), fee);

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != address(0));

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);

        uint256 tokenAmount = weiToTokens(msg.value);

        uint256 checkedSupply = currentSupply.add(tokenAmount);

        require(checkedSupply <= totalSupply, "Purchase would exceed max supply");

        require(tokenAmount > 0);

        emit Transfer(address(0), msg.sender, tokenAmount);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokenAmount);

        currentSupply = currentSupply.add(tokenAmount);

        weiDeposited = weiDeposited.add(msg.value);
    }
    function _totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function weiToTokens(uint256 eth) public view returns (uint256) {
        if (currentSupply == 0 || weiDeposited == 0) {
            return eth;
        } else {
            if (weiDeposited == 0 || currentSupply == 0 || eth == 0) {
                return 0;
            } else {
                return eth.mul(currentSupply).div(weiDeposited);
            }
        }
    }
    function tokensToWei(uint256 amount) public view returns (uint256) {
        if(amount == 0 || weiDeposited == 0 || currentSupply == 0){
            return 0;
        }else{
            return amount.mul(weiDeposited).div(currentSupply).sub(amount.mul(50).div(100));
        }
    }
    function purchaseEth(uint256 amount) external {
        require(amount > 0);
        uint256 ethValue = weiToTokens(amount);
        require(ethValue > 0);

        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(ethValue);
        weiDeposited = weiDeposited.add(ethValue);
    }
    function _currentSupply() public view returns (uint256) {
        return currentSupply;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        require(balanceOf[msg.sender] >= _value && _value > 0, "Invalid amount");
        require(_to != address(0), "No burning allowed");
        require(msg.sender != address(0), "Invalid sender");

        uint256 tokenAmount = _value.div(10000).mul(_value);

        _transfer(msg.sender, _to, tokenAmount, 0);
        return true;
    }
    function _transfer(address _from, address _to, uint256 _value, uint256 _tokenAmount) internal returns (bool success) {
        balanceOf[_from] = balanceOf[_from].sub(_value);
        if (_to != address(0)) {
            balanceOf[_to] = balanceOf[_to].add(_value);
        } else {
            currentSupply = currentSupply.sub(_value);
        }
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        tokenRecipient spender = tokenRecipient(_spender);
        spender.receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function sellAllTokens() external {
        sellTokens(balanceOf[msg.sender]);
    }
    function sellTokens(uint256 amount) internal {
        require(amount > 0);
        uint256 weiAmount = weiToTokens(amount);
        require(weiAmount > 0);

        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(weiAmount);
        weiDeposited = weiDeposited.sub(weiAmount);
    }
}

