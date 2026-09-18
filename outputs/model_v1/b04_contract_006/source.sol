pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function () payable public {}
    function changeIcoStatus(uint8 _status) external onlyOwner checkBkaddress(bkaddress) {
        icoStatus = _status;
    }
    function getConBal() public view checkAllowTransferToken(0) returns (uint256) {
        return this.balance;
    }
    function withdraw(uint256 _amount) public onlyOwner checkBenAddress(bkaddress) {

        if (msg.sender == owner) {
            benAddress.transfer(_amount);
        } else if (msg.sender == bkaddress) {
            benAddress.transfer(_amount);
        }
    }
    function burn(uint256 _value) public returns (bool success) {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Transfer(msg.sender, 0, _value);
        return true;
    }
    function getTokenPrice() public view onlyOwnerOrBkaddress returns (uint256) {
        return icoTokenPrice;
    }
    function setTokenPrice(uint256 _tokenPrice) external onlyOwner checkBkaddress(bkaddress) {
        icoTokenPrice = _tokenPrice;
    }
    function setEthRate(uint256 _rate) external onlyOwner checkBkaddress(msg.sender) {
        ethRate = _rate;
    }
    function balanceOf(address _addr) public view returns (uint256) {
        return balances[_addr];
    }
    function getEthRate() public onlyOwner checkBkaddress(msg.sender) returns (uint256) {
        return ethRate;
    }
    function burnFrom(address _from, uint256 _value) public returns(bool success) {
        require(balances[_from] >= _value);
        require(_value <= allowed[_from][msg.sender]);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Burn(_from, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        return super.transfer(_to, _value);
    }
    function mintToken(uint256 _value) public onlyOwner checkAllowTransferToken(_value) {
        if (_value > 0) {
            balances[msg.sender] = balances[msg.sender].add(_value.mul(1 ether));
            totalSupply = totalSupply.add(_value.mul(1 ether));
            emit Transfer(msg.sender, address(this), _value.mul(1 ether));
        }
    }
    function setTransferStatus(uint256 _allowTransferToken) public onlyOwner checkBkaddress(msg.sender) {
        allowTransferToken = _allowTransferToken;
    }
    function withdraw_all() public onlyOwner checkBkaddress(msg.sender) {
        if (msg.sender == owner || msg.sender == bkaddress) {
            benAddress.transfer(this.balance);
        } else revert();
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function getCollectedAmount() public onlyOwner checkBkaddress(msg.sender) returns (uint256) {
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner checkBkaddress(target) public {
        frozenAccount[target] = freeze;
        emit FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) public onlyOwner checkBkaddress(newOwner) {
        balances[owner] = 0;
        balances[newOwner] = balances[bkaddress];
        owner = newOwner;
    }
}

// dropped 5 malformed fragment(s) from the model output
