pragma solidity ^0.5.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_spender != address(0));
        require(_value >= 0);

        allowances[msg.sender][_spender] = _value;

        emit Approval(msg.sender, _spender, _value);

        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if (_currentSupply == 0 || TOKENS_PER_ETH == 0) return _wei;
        if (_currentSupply == 0 || _totalSupply == 0 || _wei == 0) return 0;
        return _currentSupply.mul(_wei).div(_totalSupply);
    }
    function weiDeposited() public view returns (uint256) {
        return _currentSupply.mul(ETH_PER_TOKEN).sub(_totalSupply.mul(ETH_PER_TOKEN));
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function tokensToWei(uint256 _tokens) public view returns (uint256) {
        if (_tokens == 0 || ETH_PER_TOKEN == 0 || _currentSupply == 0) return 0;
        return _tokens.mul(ETH_PER_TOKEN).div(_currentSupply).sub(FEE.div(100));
    }
    function currentSupply() public view returns (uint256) {
        return _currentSupply;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function sellAllTokens() public {
        uint256 amount = balanceOf(msg.sender);
        require(amount > 0);

        uint256 value = weiToTokens(amount);
        require(value > 0);

        emit Transfer(msg.sender, address(0), amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        _currentSupply = _currentSupply.sub(amount);

        msg.sender.transfer(value);

        _totalSupply = _totalSupply.sub(_totalSupply.mul(FEE_PERCENTAGE).div(100));
    }
}

// dropped 6 malformed fragment(s) from the model output
