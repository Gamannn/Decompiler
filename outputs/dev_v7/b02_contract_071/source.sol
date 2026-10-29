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

contract Decompiled {
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    mapping(address => mapping(address => uint256)) allowed;

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return initialSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success) {
        require(balanceOf(_from) >= _value && allowed[_from][msg.sender] >= _value && _value > 0);

        require(_to != address(0), "No burning allowed");
        require(_from != address(0), "Invalid sender");

        uint256 fee = _value.div(50);
        uint256 taxedValue = _value.sub(fee);

        balances[_from] = balances[_from].sub(taxedValue);
        balances[owner] = balances[owner].add(fee);
        balances[_to] = balances[_to].add(taxedValue);

        emit Transfer(_from, _to, taxedValue);
        emit Transfer(_from, owner, fee);

        return true;
    }
    function decimals() external view returns (uint8) {
        return decimals;
    }
    function purchaseTokens() external payable {

        require(msg.value > 0);

        uint256 tokenAmount = weiToTokens(msg.value);

        require(totalSupply.add(tokenAmount) <= maxSupply);

        require(tokenAmount > 0);

        emit Transfer(address(0), msg.sender, tokenAmount);

        balances[msg.sender] = balances[msg.sender].add(tokenAmount);

        totalSupply = totalSupply.add(tokenAmount);

        weiDeposited = weiDeposited.add(msg.value);
    }
    function _totalSupply() public view returns (uint256) {
        return initialSupply;
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if (initialSupply == 0 || totalSupply() == 0) {
            return _wei;
        } else if (totalSupply() != 0 && initialSupply != 0 && _wei == 0) {
            return 0;
        } else {
            return _wei.mul(initialSupply).div(totalSupply());
        }
    }
    function weiDeposited() public view returns (uint256) {
        return address(this).balance.sub(_weiReserve());
    }
    function _weiReserve() internal view returns (uint256) {
        return tokensToWei(balanceOf(owner));
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function tokensToWei(uint256 _tokens) public view returns (uint256) {
        if (_tokens == 0 || supply == 0 || price == 0) {
            return 0;
        } else {
            return _tokens.mul(price).div(1 ether).sub(_tokens.mul(price).div(1 ether).mul(50).div(100));
        }
    }
    function purchaseEth(uint256 _amount) external payable {
        require(_amount > 0);

        uint256 ethValue = weiToTokens(_amount);
        require(ethValue > 0);

        emit Transfer(msg.sender, address(0), _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);

        msg.sender.transfer(ethValue);

        weiDeposited = weiDeposited.add(ethValue);
    }
    function currentSupply() public view returns (uint256) {
        return totalSupply;
    }
    function owner() public view returns (address payable) {
        return owner;
    }
    function symbol() external view returns (string memory) {
        return symbol;
    }
    function _currentSupply() external view returns (uint256) {
        return currentSupply();
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        require(balanceOf[msg.sender] >= _value && _value > 0, "Invalid amount");
        require(_to != address(0), "No burning allowed");

        uint256 fee = _value.div(50);

        _transfer(msg.sender, address(0), fee.mul(50));
        _transfer(msg.sender, _to, _value.sub(fee));

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        if (_to != address(0)) {
            balances[_to] = balances[_to].add(_value);
        } else {
            totalSupply = totalSupply.sub(_value);
        }
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        approve(_spender, _value);
        spender.receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function sellAllTokens() external {
        sellTokens(balanceOf(msg.sender));
    }
    function sellTokens(uint256 amount) internal {
        require(amount > 0);
        uint256 weiAmount = tokensToWei(amount);
        require(weiAmount > 0);

        emit Transfer(msg.sender, address(0), amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        totalSupply = totalSupply.sub(amount);
        msg.sender.transfer(weiAmount);
        weiDeposited = weiDeposited.sub(weiAmount);
    }
}


// dropped 1 malformed fragment(s) from the model output
