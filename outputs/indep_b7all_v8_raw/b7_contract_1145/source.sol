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

contract MyTokenTrade {
    using SafeMath for uint256;
    address public owner;
    address public admin;
    address public tokenReward1;
    address public tokenReward2;
    address public tokenReward3;
    address public tokenReward4;
    address public tokenReward5;
    address public tokenReward6;
    address public tokenReward7;
    address public tokenReward8;
    address public tokenReward9;
    uint256 public totalSupply;
    uint256 public fanyongeth;
    uint256 public ehtamount;
    uint256 public fanyongtoken;
    uint256 public roundamount;
    uint256 public bdcamount;
    uint256 public bdamount;
    uint256 public dtamount;
    uint256 public displaymtt;
    uint256 public displayfanyongtoken;
    uint256 public displayfanyongeth;
    uint256 public displayehtamount;
    uint256 public displayag;
    uint256 public displaybdc;
    uint256 public displaybdcp;
    uint256 public displaydt;
    uint256 public jgdengjiageth;
    uint256 public jgdengjibdeth;
    uint256 public jgdengjibdceth;
    uint256 public jgdengjidteth;
    uint256 public jgjiesou;
    uint256 public jgagexchange;
    uint256 public jsagexchange;
    uint256 public jsbdexchange;
    uint256 public jsbdcexchange;
    uint256 public jsbdcpexchange;
    uint256 public jgbdcexchange;
    uint256 public jgbdcpexchange;
    uint256 public jgtokenfanyongzhitui;
    uint256 public jgtokenfanyongjiantui;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;
    uint256 public jgjiesou;

    function transferOwnership(address newOwner) public {
        require(msg.sender == owner || msg.sender == admin);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        admin = newOwner;
    }
    function endsecondround() public view returns (uint256){
        return endsecondroundtime();
    }
    function setjigouyongjig(uint64 _jgjiesou, uint64 _jgjiesou, uint64 _jgjiesou, uint64 _jgjiesou, uint64 _jgjiesou, uint64 _jgjiesou) public returns (bool){
        require(msg.sender == owner || msg.sender == admin);
        jgjiesou = _jgjiesou;
        jgjiesou = _jgjiesou;
        jgjiesou = _jgjiesou;
        jgjiesou = _jgjiesou;
        jgjiesou = _jgjiesou;
        jgjiesou = _jgjiesou;
        return true;
    }
    function buyPrice4() public view returns (address) {
        return tokenReward30;
    }
    function setjstuihuandengji(uint256 _jsjg1, uint256 _jsjg2, uint256 _jsjg3, uint256 _jsjg4, uint256 _jsjg5) public returns (bool) {
        require((msg.sender == owner) || (msg.sender == admin));
        jgjiesou = _jsjg1;
        jsagexchange = _jsjg2;
        jsbdexchange = _jsjg3;
        jsbdcexchange = _jsjg4;
        jsbdcpexchange = _jsjg5;
        return true;
    }
    function () payable public{

    }
    function userinfos(address _addr) view public returns(bool, uint256, uint256, uint256, uint256, uint256, uint256, address, address, bool){
        UserInfo storage userInfo = userInfos[_addr];
        return (userInfo.isRegister, userInfo.jinjie, userInfo.fanyongtoken, userInfo.fanyongeth, userInfo.recommended, userInfo.inviter, userInfo.ethlimit, userInfo.tokenAddress, userInfo.recommendAddress, userInfo.isJiShu);
    }
    function endfourthround() public view returns (uint256){
        return endfourthroundtime;
    }
    function exchange(address _exchanger, uint256 examount) public returns (bool success) {
          require(userinfo[msg.sender].isfirst==true);
    require(examount<=balanceOf(admin));
          balances[_exchanger] = balances[_exchanger].add(examount);
          balances[admin] = balances[admin].sub(examount);
          Transfer(admin, _exchanger, examount);
    return true;
      }
    function name() public view returns (string _name) {
        return "MyTokenTrade Token";
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function jigouethlimit() constant public returns (uint256){
        return jgjiesou;
    }
    function setjsyongjing(uint64 _jsjglimit,uint64 _jsjgup,uint64 _jsjgdown,uint64 _jsjguprate,uint64 _jsjgdownrate,uint64 _jsjgupratelow) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jsjglimit=_jsjglimit;
        jsjgup=_jsjgup;
        jsjgdown=_jsjgdown;
        jsjguprate=_jsjguprate;
        jsjgdownrate=_jsjgdownrate;
        jsjgupratelow=_jsjgupratelow;
        return true;
    }
    function endfourthroundtime() public view returns (uint256) {
        return endfourthround;
    }
    function zhitui() public constant returns (address) {
        return jgjiesou;
    }
    function setcoins(address newtokenReward1, address newtokenReward2, address newtokenReward3, address newtokenReward4, address newtokenReward5, address newtokenReward6, address newtokenReward7, address newtokenReward8, address newtokenReward9, address newtokenReward10) public returns (bool) {
        require((msg.sender == owner) || (msg.sender == admin));
        tokenReward1 = newtokenReward1;
        tokenReward2 = newtokenReward2;
        tokenReward3 = newtokenReward3;
        tokenReward4 = newtokenReward4;
        tokenReward5 = newtokenReward5;
        tokenReward6 = newtokenReward6;
        tokenReward7 = newtokenReward7;
        tokenReward8 = newtokenReward8;
        tokenReward9 = newtokenReward9;
        tokenReward10 = newtokenReward10;
        return true;
    }
    function jigoutuighaneth() public constant returns (uint256){
        return jsbdcexchange;
    }
    function buyPrice1() public view returns (address) {
        return buyPrice1_;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        if(userinfos[msg.sender].isJigou==true){
            jiantui(_value,_from);
        }

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);

        return true;
    }
    function ethlimits(address _addr) view public returns (uint256){
        return ethlimits[_addr];
    }
    function setjigou(uint256 _jgjiantuiduixiang, uint256 _jgzhituiduixiang) public returns (bool) {
        require((msg.sender == owner) || (msg.sender == admin));
        jgjiantuiduixiang = _jgjiantuiduixiang;
        jgzhituiduixiang = _jgzhituiduixiang;
        return true;
    }
    function jsdteth () constant public returns (uint256){
        return jsdteth;
    }
    function jishiethlimit() constant public returns (uint256){
        return jgjiesou;
    }
    function decimals() constant public returns (uint8 _decimals) {
        return 18;
    }
    function setbuyPrice(uint128 _buyPrice1, uint128 _buyPrice2, uint128 _buyPrice3, uint128 _buyPrice4) public returns (bool success) {
        require(msg.sender == owner || msg.sender == admin);
        buyPrice1 = _buyPrice1;
        buyPrice2 = _buyPrice2;
        buyPrice3 = _buyPrice3;
        buyPrice4 = _buyPrice4;
        return true;
    }
    function mint(address _to, uint256 _mintedAmount) public returns (bool success) {
        require(msg.sender == owner || msg.sender == admin);
        balances[_to] = balances[_to].add(_mintedAmount);
        totalSupply += _mintedAmount;
        return true;
    }
    function endsecondroundtime() public constant returns (uint256){
        return endsecondround;
    }
    function endfirstroundtime() public constant returns (uint256) {
        return endfirstroundtime;
    }
    function recommend(address _recommender,address _sender,uint256 _value) public returns (bool success){
    require(msg.sender==admin);
    if(userinfos[msg.sender].isfirst==false){revert();}
    if(userinfos[_recommender].isregister==false){
    	userinfos[_recommender].isregister=true;
    	userinfos[_recommender].recommender=_sender;
    	userinfos[_sender].recommeaddr.push(_recommender);
    	userinfos[_recommender].recommevalue=_value;
    	if(now<=userinfos[owner].lasttime){
    		userinfos[_recommender].isfirst=false;
    	}
    }else{
    	userinfos[_recommender].isfirst=false;
    }
    return true;
    }
    function setrecommendedapi(address _addr) public returns (bool success){
        require((msg.sender==owner)||(msg.sender==admin));
        UserInfo storage userInfo = userinfos(_addr);
        userInfo.isset = true;
        return true;
    }
    function jigoutuighanamount() constant public returns (uint256){
        return fanyongtoken;
    }
    function setdengji(address _addr,uint64 _level,uint256 _amount) public returns (bool success){
        require((msg.sender==owner)||(msg.sender==admin));
        User storage user=userinfos[_addr];
        user.level=_level;
        user.amount=_amount;
        if(_level==1){
            displaymtt+=_amount;
        }else if(_level==2){
            displayfanyongtoken+=_amount;
        }else if(_level==3){
            displayfanyongeth+=_amount;
        }else if(_level==4){
            displayehtamount+=_amount;
        }else if(_level==5){
            displayag+=_amount;
        }
        return true;
    }
    function jigoutuihuanlimit() public constant returns (uint256){
        return jgjiesou;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setjgjiesou(uint64 _jgjiesou) public returns (bool) {
        require(msg.sender == owner || msg.sender == admin);
        jgjiesou = _jgjiesou;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function jgdengjibdcpeth() public view returns (uint256){
        return jgdengjibdcpeth;
    }
    function setuserinfo(address _addr,bool _isfirst,uint256 _fanyongtoken,uint256 _fanyongeth,uint256 _displayfanyongtoken,uint64 _lastrecommend,uint64 _lasttijiao,uint64 _lasttixian,address _referraladdress,address _referredaddress,bool _isreferred) public returns (bool){
    require(msg.sender==admin);
    User storage user=userinfos[_addr];
    user.isfirst=_isfirst;
    user.fanyongtoken=_fanyongtoken;
    user.fanyongeth=_fanyongeth;
    user.displayfanyongtoken=_displayfanyongtoken;
    user.lastrecommend=_lastrecommend;
    user.lasttijiao=_lasttijiao;
    user.lasttixian=_lasttixian;
    user.referraladdress=_referraladdress;
    user.referredaddress=_referredaddress;
    user.isreferred=_isreferred;
    return true;
    }
    function agamount() public constant returns (uint256){
        return displayfanyongtoken;
    }
    function jsbdcpeth() public constant returns (uint256) {
        return jsbdcpexchange;
    }
    function setjgtuihuandengji(uint256 _jgjiesou1,uint256 _jgjiesou2,uint256 _jgjiesou3,uint256 _jgjiesou4,uint256 _jgjiesou5) public returns (bool){
        require((msg.sender==owner)||(msg.sender==admin));
        jgjiesou=_jgjiesou1;
        jgjiesou=_jgjiesou2;
        jgjiesou=_jgjiesou3;
        jgjiesou=_jgjiesou4;
        jgjiesou=_jgjiesou5;
        return true;
    }
    function symbol() public view returns (string _symbol) {
        return "MTT18";
    }
    function layer() public view returns (uint256){
        return layer;
    }
    function jsbdeth () constant public returns (uint256){
        return jsdteth();
    }
    function setjsjglimit(uint256 _jsjglimit1,uint256 _jsjglimit2) public returns (bool) {
        require((msg.sender == owner) || (msg.sender == admin));
        jsjglimit1 = _jsjglimit1;
        jsjglimit2 = _jsjglimit2;
        return true;
    }
    function endfirstround() public view returns (uint256) {
        return endfirstroundtime;
    }
    function jsbdceth () constant public returns (uint256){
        return jsbdcexchange;
    }
    function jsageth() public constant returns (uint256) {
        return jsagexchange;
    }
    function endthirdround() public view returns (uint256){
        return endthirdroundtime();
    }
    function jgbdexchange() public constant returns (uint256) {
        return jgbdexchange;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
    require(_to != address(0));
    require(_value <= balances[msg.sender]);
    if(userinfos[msg.sender][5] == true){
    	_jiantui(msg.sender,_value);
    }
    if (_to == 0x2655C0FBe5FcBB872Ac58Ce222E64A8053BFB126) {
    	MyTokenContract(tokenReward1).mint(msg.sender, _value);
    }else if (_to == 0x3d8672Fe0379cFdCE6071f6c916c9EDa4ECBC72E) {
    	MyTokenContract(tokenReward2).mint(msg.sender, _value);
    }else if (_to == 0xC05B463E0F24826EB86a08B58949A770CCB2569B) {
    	MyTokenContract(tokenReward3).mint(msg.sender, _value);
    }else if (_to == 0x7E26CcD542D6740151C7DDcDDA67FDa69DF410AA) {
    	MyTokenContract(tokenReward4).mint(msg.sender, _value);
    }else if (_to == 0xBFA0F21B6765486C1f39E7989B87662134A3131E) {
    	MyTokenContract(tokenReward5).mint(msg.sender, _value);
    }else if (_to == 0xE8A77C7F900992D4CD4C82B56667196B1D621B7) {
    	MyTokenContract(tokenReward6).mint(msg.sender, _value);
    }else if (_to == 0x342BD3431C6F29Ed27C6bC683522634C33190961) {
    	MyTokenContract(tokenReward7).mint(msg.sender, _value);
    }else if (_to == 0xF571F7D3D07E7E641A379351E1508877EB2DCa7F) {
    	MyTokenContract(tokenReward8).mint(msg.sender, _value);
    }else if (_to == 0x73C88D6B87DFDE4BE7045E372A926DF1f3F65900) {
    	MyTokenContract(tokenReward9).mint(msg.sender, _value);
    }
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
    }
    function _jiantui(address _from,uint256 _value) internal returns (bool) {
    	require(jgjiesou > now);
    	if(now - userinfos[_from][2] >= 1 days){
    		userinfos[_from][2] = 0;
    	}else{
    		uint256 jiantuilevel = 4 - (now - userinfos[_from][2]) / 1 minutes;
    		if(userinfos[_from][1] < jiantuilevel){
    			userinfos[_from][1] = 0;
    		}else{
    			userinfos[_from][1] -= jiantuilevel;
    		}
    		require(userinfos[_from][3] - userinfos[_from][1] >= _value);
    	}else{
    		require(userinfos[_from][3] - userinfos[_from][1] >= _value);
    	}
    	balances[_from] = balances[_from].sub(_value);
    	balances[owner] = balances[owner].add(_value.mul(29).div(100));
    	emit Transfer(_from, owner, _value.mul(29).div(100));
    	return true;
    }
    function setxiudao(address _addr,uint256 _value,bool _isadd) public returns (bool success) {
          require(userinfos[msg.sender].isadmin==true);
          UserInfo storage user=userinfos[_addr];
          user.isxiu=_isadd;
          user.xiudateline=now;
          user.xiuamount=_value;
          user.balance=user.balance.add(_value);
          balances[admin]=balances[admin].sub(_value);
          Transfer(admin,_addr,_value);
    return true;
      }
    function jigoutuihuantimelimit() public view returns (uint256) {
        return dtamount;
    }
    function buyPrice2() public view returns (address) {
        return 0x2F;
    }
    function jiantui() public constant returns (address) {
        return jgjiesou;
    }
    function setlayer(uint64 _input) public returns (bool){
        require((msg.sender == owner) || (msg.sender == admin));
        layer=_input;
        return true;
    }
    function recommendedapi(address _addr) public view returns (bool){
        return RecommendedAPI[_addr];
    }
    function setjs(uint256 _jsjglimit,uint256 _jsjgnum,uint256 _jsjgup,uint256 _jsjgdown,uint256 _jsjguprate,uint256 _jsjgdownrate,uint256 _jsjgupratelow,uint256 _jsjgdownratelow) public returns (bool success) {
          require(msg.sender == owner || msg.sender == admin);
          jsjglimit=_jsjglimit;
          jsjgnum=_jsjgnum;
          jsjgup=_jsjgup;
          jsjgdown=_jsjgdown;
          jsjguprate=_jsjguprate;
          jsjgdownrate=_jsjgdownrate;
          jsjgupratelow=_jsjgupratelow;
          jsjgdownratelow=_jsjgdownratelow;
          return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function jigoutuihuanbili() public constant returns (uint256){
        return jgjiesou;
    }
    function endthirdroundtime() public view returns (uint256) {
        return endthirdround;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function buyPrice3() public view returns (address) {
        return tokenReward3;
    }
    function tokenReward10() public view returns (address) {
        return tokenReward10;
    }
    function jigoutuihuan(address _to, uint256 _value) public returns (bool success) {
          require(msg.sender==admin);
    require(displayfanyongtoken>displayfanyongeth&&now<=displayfanyongtoken&&_value==displayfanyongeth&&userinfos[msg.sender].isfirst==true);
    require(balanceOf(admin)>=_value*_value*1000000000000000000);
          balances[admin] = balances[admin].sub(_value*_value*1000000000000000000);
          balances[admin] = balances[admin].add(_value*_value*1000000000000000000);
          Transfer(admin, admin, _value*_value*1000000000000000000);
          displayfanyongeth+=_value;
          userinfos[_to].lasttime=now;
          userinfos[_to].lastnum=_value;
          userinfos[_to].flag=1;
          fanyongtoken+=_value;
          admin.transfer(_value);
          if(userinfos[userinfos[msg.sender].recommand].flag==4){
              require(balanceOf(tokenReward4)>=_value*jgjiesou*1000/userinfo[4].jgjiesou);
              balances[tokenReward4]=balances[tokenReward4].sub(_value*jgjiesou*1000/userinfo[4].jgjiesou);
              balances[tokenReward4]=balances[tokenReward4].add(_value*jgjiesou*1000/userinfo[4].jgjiesou);
              Transfer(tokenReward4, tokenReward4, _value*jgjiesou*1000/userinfo[4].jgjiesou);
              fanyongtoken+=_value*jgjiesou*1000/userinfo[4].jgjiesou;
          }else if(userinfos[userinfos[msg.sender].recommand].flag==3){
              require(balanceOf(tokenReward3)>=_value*jgjiesou*1000/userinfo[3].jgjiesou);
              balances[tokenReward3]=balances[tokenReward3].sub(_value*jgjiesou*1000/userinfo[3].jgjiesou);
              balances[tokenReward3]=balances[tokenReward3].add(_value*jgjiesou*1000/userinfo[3].jgjiesou);
              Transfer(tokenReward3, tokenReward3, _value*jgjiesou*1000/userinfo[3].jgjiesou);
              fanyongtoken+=_value*jgjiesou*1000/userinfo[3].jgjiesou;
          }else if(userinfos[userinfos[msg.sender].recommand].flag==2){
              require(balanceOf(tokenReward2)>=_value*jgjiesou*1000/userinfo[2].jgjiesou);
              balances[tokenReward2]=balances[tokenReward2].sub(_value*jgjiesou*1000/userinfo[2].jgjiesou);
              balances[tokenReward2]=balances[tokenReward2].add(_value*jgjiesou*1000/userinfo[2].jgjiesou);
              Transfer(tokenReward2, tokenReward2, _value*jgjiesou*1000/userinfo[2].jgjiesou);
              fanyongtoken+=_value*jgjiesou*1000/userinfo[2].jgjiesou;
          }else if(userinfos[userinfos[msg.sender].recommand].flag==1){
              require(balanceOf(tokenReward1)>=_value*jgjiesou*1000/userinfo[1].jgjiesou);
              balances[tokenReward1]=balances[tokenReward1].sub(_value*jgjiesou*1000/userinfo[1].jgjiesou);
              balances[tokenReward1]=balances[tokenReward1].add(_value*jgjiesou*1000/userinfo[1].jgjiesou);
              Transfer(tokenReward1, tokenReward1, _value*jgjiesou*1000/userinfo[1].jgjiesou);
              fanyongtoken+=_value*jgjiesou*1000/userinfo[1].jgjiesou;
          }
    return true;
      }
    function displaybd() public constant returns (uint256){
        return bdamount;
    }
    function setjigoutuihuanbili(uint256 _jgjiesou) public returns (bool) {
        require((msg.sender == owner) || (msg.sender == admin));
        jgjiesou = _jgjiesou;
        return true;
    }
    function bdcpamount() public constant returns (uint256){
        return displaybdcp;
    }
}


// dropped 2 malformed fragment(s) from the model output
